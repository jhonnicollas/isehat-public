# Data Flow

**Document purpose**: Describe how data flows through the iSehat system at a public-safe level.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, data privacy reviewers, security reviewers
**Scope**: User data lifecycle, AI data flow, content data flow, cross-component data boundaries
**Out of scope**: Exact schema, column names, query patterns, internal data structures
**Assumptions**: Reader has read [System Architecture](06_SYSTEM_ARCHITECTURE.md)
**Related documents**: [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Security Model](09_SECURITY_MODEL.md), [AI Safety](10_AI_SAFETY.md)

---

## 1. User Data Lifecycle

```text
Creation:    User registers (email + password or Google OAuth).
             → Account created in D1 (shared database).
             → Profile data stored (name, birth year, gender, relationship type).

Input:       User logs health measurements via End-User App.
             → SPA sends to Worker #1 via Pages Function proxy.
             → Worker #1 validates, stores in D1.
             → Worker #1 runs deterministic metric rules (severity, status).
             → Result returned to user (with any safety guidance).

Tracking:    User logs cycle, symptoms, weight, blood pressure, blood sugar.
             → Each entry validated against rules (e.g., overhydration > 5000ml → safety event).
             → Trends calculated from historical data.
             → Calendar projections generated for cycle tracking.

Access:      User views trends, reports, history.
             → Worker #1 queries D1, aggregates, returns structured data.
             → User can export a structured doctor report (PDF-ready format).

Sharing:     User can grant family member or caregiver access.
             → Permission model: owner OR explicit family permission OR restricted admin.
             → All access logged to audit log table.

Deletion:    User can request data deletion.
             → Worker #1 marks data for retention cleanup.
             → Worker #3 (Jobs) processes deletion via cron retention job.
             → Vectorize vectors for that user are purged.
```

## 2. AI Data Flow

### Context Assembly

```text
1. User sends a health question in chat UI.
2. Worker #1 authenticates, checks entitlement + quota.
3. Worker #1 calls Worker #2 (AI) via Service Binding.
4. Worker #2 assembles context package:
   a. User profile (age range, gender, relevant conditions)
   b. Recent measurements (last N entries by type)
   c. Active symptoms and red flags
   d. Deterministic metric rule results
   e. Cycle/pregnancy/lactation context (if applicable)
   f. Relevant Vectorize memory (per-user namespace)
5. Context package is assembled server-side. Client cannot inject context.
```

### Model Routing

```text
1. Worker #2 sends prompt to AI Gateway.
2. AI Gateway routes to primary model (external provider).
3. If primary fails: AI Gateway falls back to secondary model.
4. If secondary fails: AI Gateway falls back to Workers AI (built-in).
5. Each model call is logged to model run log table.
```

### Safety Processing

```text
BEFORE LLM call:
  1. Deterministic red-flag pre-check runs on user input.
  2. If emergency detected → emergency template returned, NO LLM call.
  3. Prompt injection detection runs on user input.
  4. If injection detected → request blocked, logged.

AFTER LLM call:
  1. 13-detector safety runtime processes LLM output.
  2. Each detector checks for a specific violation type.
  3. Violations result in: block, rewrite, or flag (per detector logic).
  4. Medical disclaimer is attached (mandatory, non-skippable).
  5. Any safety flag is logged to safety flag log table.
```

### AI Memory (Vectorize)

```text
Writing:
  1. After a successful AI chat exchange, relevant context is embedded.
  2. Embedding (768-dimensional) is written to Vectorize.
  3. Namespace is server-derived: user:{userId} (client cannot override).
  4. Per-user limit enforced (max vectors per user).

Reading:
  1. Before generating a response, Worker #2 queries Vectorize.
  2. Query uses the user's namespace only (cross-user access blocked).
  3. Top-K similar memories are included in context package.
  4. Memories are presented as context, NOT as clinical proof.

Deletion:
  1. User can request AI memory deletion.
  2. Worker #2 purges all vectors in the user's namespace.
  3. Retention cron (Worker #3) handles periodic cleanup.
```

## 3. Content Data Flow

```text
Creation:    Editor creates article in Content Engine admin UI.
             → SPA sends to Worker #5 via Pages Function proxy.
             → Worker #5 stores in Content D1 (separate database).
             → Editorial workflow: draft → review → publish.

Publishing:  Editor publishes article.
             → Worker #5 marks as published in Content D1.
             → Content sync triggers to Public Website content source.
             → Public Website rebuilds (SSG) with new content.
             → New article appears on isehat.biz.id.

Consumption: Public visitor reads article on isehat.biz.id.
             → Static page served from Cloudflare Pages edge cache.
             → No backend call needed (fully pre-rendered).

Isolation:   Content D1 is separate from main application D1.
             → No cross-database queries.
             → No shared schema.
             → Content data cannot leak into user data flows.
```

## 4. WhatsApp Data Flow

```text
Inbound:
  1. User sends WhatsApp message to iSehat number.
  2. WhatsApp Engine (VPS, Baileys) receives message.
  3. Engine forwards to Worker #4 (Webhooks) via Cloudflare Tunnel.
  4. Worker #4 verifies webhook secret.
  5. Worker #4 processes or forwards to Worker #1/#2.
  6. Response generated and returned to WhatsApp Engine.
  7. Engine sends reply via Baileys.

Outbound:
  1. Worker #3 (Jobs) or Worker #1 triggers a notification.
  2. Message sent to WhatsApp Engine via Cloudflare Tunnel.
  3. Engine sends via Baileys WhatsApp library.
  4. Message order and deduplication enforced by Worker #4.

Security:
  - Webhook secret verified on every inbound message.
  - Message content is sensitive data (gated by consent).
  - No plaintext message content in logs.
```

## 5. Cross-Component Data Boundaries

```text
┌─────────────────────────────────────────────────────────────┐
│                    DATA BOUNDARY MAP                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  User Data (Main D1)                                         │
│  ├── Accessible: Workers #1, #2, #3, #4                     │
│  ├── NOT accessible: Worker #5, frontend apps               │
│  └── Isolation: Per-user row-level access enforced           │
│                                                              │
│  Content Data (Content D1)                                   │
│  ├── Accessible: Worker #5 only                              │
│  ├── NOT accessible: Workers #1-#4, frontend apps           │
│  └── Isolation: Separate D1 instance, no shared schema       │
│                                                              │
│  AI Memory (Vectorize)                                       │
│  ├── Accessible: Worker #2 only                              │
│  ├── Namespace: user:{userId} (server-derived, unoverrideable)│
│  └── Isolation: Cross-user access blocked by safety detector │
│                                                              │
│  AI Config (KV)                                              │
│  ├── Accessible: Worker #2 only                              │
│  ├── Contents: Model routing, prompt templates, safety rules│
│  └── Isolation: Not accessible from any other component      │
│                                                              │
│  Logs & Assets (R2)                                          │
│  ├── Accessible: Workers #1, #3, #4                         │
│  ├── Contents: Log archives, eval datasets, backups         │
│  └── Isolation: Not accessible from frontend or Worker #5    │
│                                                              │
│  WhatsApp Session (VPS filesystem)                           │
│  ├── Accessible: WhatsApp Engine only                        │
│  ├── Contents: Baileys auth state, session keys              │
│  └── Isolation: Not accessible from any Worker               │
└─────────────────────────────────────────────────────────────┘
```

## 6. Data Retention

```text
Scheduled retention jobs (Worker #3, 6 cron triggers):

1. Expired session cleanup
2. Old audit log archival (to R2)
3. Old model run log archival (to R2)
4. Stale safety flag cleanup
5. Inactive user data archival
6. Vectorize memory pruning (per-user limit enforcement)

Each job runs on a defined schedule and logs execution to audit log table.
```

## 7. Sensitive Data Categories

The following data categories are classified as sensitive and require consent-gated access:

```text
1.  Symptom detail and red flag detail
2.  Cycle tracking data
3.  Pregnancy, lactation, menopause status
4.  AI memory (Vectorize content)
5.  Doctor report detail
6.  Caregiver access details
7.  WhatsApp message content
8.  AI clinical chat content
9.  Support/admin sensitive access logs
```

Access to sensitive data requires: owner access OR explicit family permission OR restricted admin permission + audit log entry.
