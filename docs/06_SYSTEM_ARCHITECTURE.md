# System Architecture

**Document purpose**: Describe the high-level system architecture of iSehat at a public-safe level.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, architecture reviewers, accelerator programs
**Scope**: Component topology, deployment model, data boundaries, request flow
**Out of scope**: Internal route names, endpoint paths, binding names, database schema, secret names
**Assumptions**: Reader has read [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md)
**Related documents**: [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md), [Technology Stack](07_TECHNOLOGY_STACK.md), [Data Flow](08_DATA_FLOW.md), [Cloudflare Infrastructure](11_CLOUDFLARE_INFRASTRUCTURE.md)

---

## 1. Architecture Overview

iSehat uses an edge-first, multi-component architecture deployed on the Cloudflare global network with a single VPS-based WhatsApp gateway connected via Cloudflare Tunnel. The architecture is designed for low-latency user experience, strong data isolation, and safe AI integration.

### Design Principles

```text
1. Edge-first: User requests are handled at the nearest Cloudflare edge location.
2. Component isolation: Each component has its own deployment, scaling, and failure boundary.
3. Data boundary separation: The main application database and the Content Engine database are separate D1 instances with no shared schema.
4. Safety-first AI: AI is layered behind deterministic safety rules, never as the sole source of medical information.
5. No server-side session state in edge memory: Sessions are persisted in encrypted HTTP-only cookies.
6. Static-first public surfaces: The public website is pre-rendered (SSG) for performance and SEO.
```

## 2. Component Topology

```text
┌─────────────────────────────────────────────────────────┐
│                    User Devices                          │
│  (Browser / PWA / Mobile web)                            │
└──────┬──────────────────┬──────────────────┬────────────┘
       │                  │                  │
       ▼                  ▼                  ▼
┌─────────────┐   ┌─────────────┐    ┌─────────────┐
│  Public     │   │  End-User   │    │  Content    │
│  Website    │   │  App (SPA)  │    │  Engine     │
│  (SSG)      │   │  + PWA      │    │  (Admin)    │
│             │   │             │    │             │
│ Cloudflare  │   │ Cloudflare  │    │ Cloudflare  │
│   Pages     │   │   Pages +   │    │   Pages +   │
│             │   │   Function  │    │   Function  │
│             │   │   proxy     │    │   proxy     │
└─────────────┘   └──────┬──────┘    └──────┬──────┘
                         │                   │
                         ▼                   ▼
              ┌──────────────────────────────────┐
              │     Cloudflare Workers (edge)     │
              │                                   │
              │  ┌─────────┐  ┌─────────┐         │
              │  │ Worker  │  │ Worker  │         │
              │  │   #1    │  │   #5    │         │
              │  │ (API)   │  │(Content)│         │
              │  └────┬────┘  └────┬────┘         │
              │       │            │              │
              │       │  Service   │              │
              │       │  Binding   │              │
              │       ▼            │              │
              │  ┌─────────┐       │              │
              │  │ Worker  │       │              │
              │  │   #2    │       │              │
              │  │  (AI)   │       │              │
              │  └────┬────┘       │              │
              │       │            │              │
              │  ┌────┴────┐       │              │
              │  │ Worker  │       │              │
              │  │   #3    │       │              │
              │  │ (Jobs)  │       │              │
              │  └────┬────┘       │              │
              │       │            │              │
              │  ┌────┴────┐       │              │
              │  │ Worker  │       │              │
              │  │   #4    │       │              │
              │  │(Webhook)│       │              │
              │  └────┬────┘       │              │
              └───────┼────────────┘              │
                      │                            │
         ┌────────────┼────────────┐              │
         ▼            ▼            ▼              ▼
    ┌─────────┐  ┌─────────┐  ┌─────────┐   ┌──────────┐
    │   D1    │  │   R2    │  │Vectorize│   │Content D1│
    │(Shared) │  │(Logs/   │  │(AI mem) │   │(Separate)│
    │ W1-W4   │  │ Assets) │  │  W2     │   │   W5     │
    └─────────┘  └─────────┘  └─────────┘   └──────────┘
                      │
                      ▼
              ┌─────────────┐
              │  WhatsApp   │
              │  Engine     │
              │  (VPS)      │
              │  Baileys +  │
              │  PM2        │
              │             │
              │  Cloudflare │
              │  Tunnel     │
              └─────────────┘
```

## 3. Component Roles

### Frontend Applications

| Component | Hosting | Rendering | Auth | Database Access |
|---|---|---|---|---|
| Public Website | Cloudflare Pages | Static (SSG) | None | None |
| End-User App | Cloudflare Pages + Pages Function proxy | Client-side SPA + PWA | HTTP-only session cookie | Via Worker #1 API only |
| Content Engine | Cloudflare Pages + Pages Function proxy | Client-side SPA | HTTP-only session cookie | Via Worker #5 API only |

### Backend Workers

| Worker | Primary Responsibility | Service Binding | Database |
|---|---|---|---|
| #1 (API) | Public API, authentication, user data, measurements, cycle tracking, reports | Calls #2 (AI) via Service Binding | Shared D1 |
| #2 (AI) | AI Clinical Copilot orchestration, safety runtime, model routing, memory | Called by #1 | Shared D1 + Vectorize + KV + Durable Objects |
| #3 (Jobs) | Cron triggers, queue consumers, data retention, scheduled evaluations | None (cron + queue only) | Shared D1 + R2 |
| #4 (Webhooks) | External webhook gateway (WhatsApp, Telegram, payment provider) | None (webhook ingress) | Shared D1 |
| #5 (Content) | Content Engine backend, editorial workflow, publishing | None | Separate Content D1 |

### VPS Engine

| Component | Hosting | Purpose | Connection |
|---|---|---|---|
| WhatsApp Engine | VPS (Node.js + PM2) | Baileys WhatsApp library, session management, message relay | Cloudflare Tunnel (no public IP exposed) |

## 4. Request Flow

### Standard User Request (Measurement Logging)

```text
1. User opens End-User App in browser.
2. SPA loads from Cloudflare Pages (cached at edge).
3. User logs measurement in the UI.
4. SPA sends API request to the Pages Function proxy.
5. Pages Function proxies to Worker #1 (API).
6. Worker #1 authenticates via HTTP-only session cookie.
7. Worker #1 validates input, writes to shared D1.
8. Worker #1 runs deterministic metric rules (severity, status).
9. Worker #1 returns structured response to SPA.
10. SPA updates UI with result + any safety guidance.
```

### AI Clinical Chat Request

```text
1. User sends a health question in the End-User App chat UI.
2. SPA sends request via Pages Function proxy to Worker #1.
3. Worker #1 authenticates user, checks entitlement + quota.
4. Worker #1 calls Worker #2 (AI) via Service Binding.
5. Worker #2 runs deterministic red-flag pre-check (before any LLM call).
6. If emergency detected: Worker #2 returns emergency template only (no LLM).
7. If safe: Worker #2 assembles context package (user history, metric rules).
8. Worker #2 routes to AI model via AI Gateway (with fallback chain).
9. Worker #2 runs safety runtime on LLM output (13 detectors).
10. Worker #2 attaches mandatory medical disclaimer.
11. Worker #2 logs model run + any safety flags.
12. Worker #2 returns safe response to Worker #1.
13. Worker #1 returns to SPA for display.
```

### WhatsApp Message Flow

```text
1. User sends WhatsApp message to iSehat number.
2. WhatsApp Engine (VPS, Baileys) receives message.
3. Engine forwards to Worker #4 (Webhooks) via HTTPS.
4. Worker #4 verifies webhook secret.
5. Worker #4 processes message or forwards to Worker #1/#2 via Service Binding.
6. Response generated and sent back to WhatsApp Engine.
7. Engine sends reply via Baileys WhatsApp library.
```

### Content Publishing Flow

```text
1. Editor logs into Content Engine admin UI.
2. SPA loads from Cloudflare Pages (Content Engine).
3. Editor creates/edits article via Pages Function proxy to Worker #5.
4. Worker #5 authenticates editor, writes to Content D1 (separate from app D1).
5. Editor publishes article.
6. Worker #5 triggers content sync to Public Website content source.
7. Public Website rebuilds (SSG) with new content.
```

## 5. Data Boundaries

```text
Main Application Database (D1, shared by Workers #1-#4)
├── User accounts and profiles
├── Health measurements (blood pressure, blood sugar, weight, etc.)
├── Cycle tracking data
├── Symptom logs
├── Safety events
├── AI chat history
├── Audit logs
├── Model run logs
├── Safety flag logs
├── Admin/governance tables
└── Plan/entitlement/quota tables

Content Engine Database (D1, separate, Worker #5 only)
├── Articles and editorial content
├── Content categories and tags
├── Editorial workflow state
├── Media/asset references
└── Content-specific audit logs

Vectorize Index (Worker #2 only)
├── Per-user namespaces (user:{userId})
├── AI memory vectors (embeddings)
└── NOT shared across users

R2 Object Storage (Workers #1, #3, #4)
├── Log archives
├── Evaluation datasets
├── Backup snapshots
└── Public assets

KV Namespace (Worker #2 only)
├── AI model routing config
├── Prompt template cache
└── Safety rule cache
```

## 6. Security Boundaries

```text
1. No frontend component has direct database access.
   All data access goes through the corresponding Worker API.

2. Worker #2 (AI) is NOT publicly accessible.
   It is reachable only via Service Binding from Worker #1.

3. Worker #3 (Jobs) has no public API.
   It runs only cron triggers and queue consumers.

4. The Content Engine database is isolated from the main application database.
   No cross-database queries. No shared schema.

5. The WhatsApp Engine VPS does not expose a public IP.
   It connects to Worker #4 via Cloudflare Tunnel.

6. All authentication uses HTTP-only session cookies.
   No tokens in localStorage. No plaintext credentials in any storage.

7. Vectorize namespaces are server-derived (user:{userId}).
   Client requests cannot override the namespace.
```

## 7. Deployment Model

```text
Cloudflare Pages (3 frontend apps)
  → Each deployed as a separate Pages project.
  → Pages Function proxy routes API calls to the corresponding Worker.
  → Static assets served from edge cache.

Cloudflare Workers (5 backend workers)
  → Each deployed as a separate Worker.
  → Service Bindings configured for inter-worker calls.
  → D1, R2, Vectorize, KV, Durable Objects bindings per worker.

VPS (WhatsApp Engine)
  → Node.js application managed by PM2.
  → Cloudflare Tunnel provides secure ingress/egress.
  → No public IP address.
```

## 8. Scalability Considerations

```text
- Workers scale automatically with Cloudflare's edge network.
- D1 has read replicas and automatic scaling.
- Vectorize handles up to 10M vectors per index (per-user limit enforced).
- The WhatsApp Engine VPS is a single instance (WhatsApp session is stateful).
- Queue consumers (Worker #3) scale with queue depth.
- The public website (SSG) has no runtime scaling needs.
```

## 9. Failure Modes and Resilience

```text
If Worker #2 (AI) is unavailable:
  → Worker #1 degrades gracefully (non-AI features remain functional).
  → AI chat returns a safe fallback message, not an error.

If D1 is unavailable:
  → Workers return 503 with retry guidance.
  → No data loss (D1 is durable).

If the WhatsApp Engine VPS is down:
  → WhatsApp messages queue at the provider level.
  → Engine resumes on restart (Baileys session is persisted).

If Vectorize is unavailable:
  → AI memory retrieval degrades (chat works without memory context).
  → No user data loss (vectors are durable).

If Cloudflare Tunnel is down:
  → WhatsApp Engine cannot reach Worker #4.
  → Messages queue and process on tunnel restore.
```
