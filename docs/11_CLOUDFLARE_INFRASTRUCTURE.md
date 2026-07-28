# Cloudflare Infrastructure

**Document purpose**: Describe the Cloudflare platform services used by iSehat and their roles.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Infrastructure reviewers, DevOps reviewers, accelerator programs
**Scope**: All Cloudflare services, their purpose, which component uses them, and why
**Out of scope**: Internal binding names, account IDs, zone IDs, API tokens, exact config values
**Assumptions**: Reader has read [System Architecture](06_SYSTEM_ARCHITECTURE.md) and [Technology Stack](07_TECHNOLOGY_STACK.md)
**Related documents**: [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Technology Stack](07_TECHNOLOGY_STACK.md), [ADR 0003 — Cloudflare-First Platform](adr/0003-cloudflare-first-platform.md)

---

## 1. Platform Overview

iSehat is built entirely on the Cloudflare platform, using 14 distinct Cloudflare services. The architecture is edge-first, meaning user requests are handled at the nearest Cloudflare data center rather than a single origin server. A single VPS-based WhatsApp gateway connects to the edge via Cloudflare Tunnel.

### Why Cloudflare-First?

```text
1. Global edge network:        330+ cities, sub-50ms latency for most users in Indonesia.
2. Zero cold starts:           Workers run at edge with no cold-start penalty.
3. Integrated AI services:     Workers AI, Vectorize, AI Gateway, AI Search built-in.
4. D1 SQLite at edge:          Relational database with read replicas.
5. Cost efficiency:            Pay-per-request model, no idle server costs.
6. Security:                   Automatic TLS, DDoS protection, WAF, bot management.
7. Developer experience:       Wrangler CLI, Git integration, preview deployments.
```

## 2. Service Inventory

### Compute

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| Cloudflare Pages | 3 frontend apps | Static hosting + Pages Function proxy | Git-integrated, preview deployments |
| Pages Functions | End-User App, Content Engine | API proxy to backend Workers | Runs at edge, routes to correct Worker |
| Cloudflare Workers | Workers #1-#5 | Edge compute (API, AI, jobs, webhooks, content) | No cold start, auto-scaling |
| Durable Objects | Worker #2 | Stateful session management, rate limiting | Single-instance consistency |

### Database

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| D1 (SQLite at edge) | Workers #1-#4 (shared), Worker #5 (separate) | Relational database | Read replicas, automatic backups |

### Storage

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| R2 (Object Storage) | Workers #1, #3, #4 | Log archives, eval datasets, backups, assets | S3-compatible, no egress fees |
| KV (Key-Value) | Worker #2 | Config cache, prompt templates, safety rules | Eventually consistent, edge-cached |

### AI

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| Workers AI | Worker #2 | Built-in AI models (embedding + inference fallback) | Runs at edge, no external API needed |
| Vectorize | Worker #2 | AI memory vector store | Per-user namespaces, 768-dim embeddings |
| AI Search | Worker #2 | Semantic search over user context | Hybrid vector + keyword search |
| AI Gateway | Worker #2 | AI model routing, caching, rate limiting | Fallback chain, cost tracking |

### Async Processing

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| Cron Triggers | Worker #3 | 6 scheduled retention + evaluation jobs | Cron expressions, edge execution |
| Queues | Worker #3 | Async job processing (batch, background) | At-least-once delivery |

### Connectivity

| Service | Used By | Purpose | Key Property |
|---|---|---|---|
| Cloudflare Tunnel | WhatsApp Engine (VPS) | Secure tunnel from VPS to edge | No public IP, encrypted, authenticated |

## 3. D1 Database Strategy

```text
Main Application Database (shared D1):
  - Used by Workers #1, #2, #3, #4
  - Contains: user accounts, measurements, cycle data, symptoms, safety events,
    AI chat history, audit logs, model run logs, safety flag logs, admin tables
  - All user-facing application data lives here

Content Engine Database (separate D1):
  - Used by Worker #5 only
  - Contains: articles, categories, tags, editorial workflow, media references
  - Completely isolated from main database
  - No shared schema, no cross-database queries

Why two databases?
  1. Isolation: Content data cannot leak into user data flows.
  2. Independence: Content Engine can be maintained without touching user database.
  3. Security: Different access patterns, different audit requirements.
```

## 4. Vectorize Strategy

```text
Index:          Single Vectorize index (Worker #2 only)
Namespaces:     Per-user (user:{userId}) — server-derived, client cannot override
Embedding dim:  768 (Workers AI embedding model)
Per-user limit: Enforced maximum vectors per user
Alert threshold: 80% of capacity triggers monitoring
Cross-user:     Blocked by crossUserLeakDetector (safety runtime)
Role:           Context enrichment ONLY — never used as clinical proof
Deletion:       User-requested + retention cron cleanup
```

## 5. AI Gateway Strategy

```text
Purpose:        Route AI requests across providers with fallback
Routing chain:  Primary external → Secondary external → Workers AI (built-in)
Benefits:
  - Resilience: If primary provider is down, fallback to secondary.
  - Cost optimization: Cache frequent queries, track token costs.
  - Rate limiting: Per-user and global rate limits at gateway level.
  - Observability: All model calls logged with latency, tokens, success/failure.

NOT a Cloudflare binding:
  - AI Gateway is configured via environment variables, not a Worker binding.
  - Uses Cloudflare account credentials for authentication.
```

## 6. KV Strategy

```text
Used by:        Worker #2 only
Contents:
  - AI model routing configuration
  - Prompt template cache (versioned)
  - Safety rule cache
Properties:
  - Eventually consistent (suitable for config, not user data)
  - Edge-cached (low read latency)
  - TTL-based expiration
```

## 7. Durable Objects Strategy

```text
Used by:        Worker #2 only
Use cases:
  - Session state management (AI chat sessions)
  - Rate limiting (per-user, per-IP)
Properties:
  - Single-instance consistency (strong consistency within a DO)
  - Auto-scales across edge locations
  - Stateful — persists across requests
```

## 8. R2 Strategy

```text
Used by:        Workers #1, #3, #4
Contents:
  - Log archives (audit logs, model run logs, safety flags)
  - Evaluation datasets (for AI safety testing)
  - Backup snapshots
  - Public assets (if any large assets)
Properties:
  - S3-compatible API
  - No egress fees (cost-efficient for archives)
  - Lifecycle rules for automatic archival/deletion
```

## 9. Cloudflare Tunnel Strategy

```text
Used by:        WhatsApp Engine (VPS)
Purpose:        Secure connection from VPS to Worker #4 (Webhooks)
How it works:
  1. VPS runs cloudflared daemon.
  2. Daemon establishes outbound tunnel to Cloudflare edge.
  3. Worker #4 sends requests to the tunnel URL.
  4. Tunnel forwards to VPS local service.

Benefits:
  - No public IP exposed (VPS is invisible to the internet)
  - Encrypted end-to-end
  - Authenticated (Cloudflare Access policies)
  - No inbound firewall rules needed on VPS
```

## 10. Cron Triggers

```text
Used by:        Worker #3
Jobs (6 total):
  1. Expired session cleanup
  2. Old audit log archival → R2
  3. Old model run log archival → R2
  4. Stale safety flag cleanup
  5. Inactive user data archival
  6. Vectorize memory pruning

Each job runs on a defined cron schedule.
Each job logs execution to audit log table.
```

## 11. Pages Functions

```text
Used by:        End-User App, Content Engine
Purpose:        API proxy from Pages frontend to backend Workers
How it works:
  1. Frontend SPA makes API request to same-origin path.
  2. Pages Function intercepts the request.
  3. Pages Function proxies to the correct backend Worker URL.
  4. Response returned to SPA.

Benefits:
  - Same-origin requests (no CORS issues)
  - Edge-cached static assets + dynamic API proxy in one deployment
  - No separate API gateway needed
```
