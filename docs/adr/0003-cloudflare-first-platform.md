# ADR 0003 — Cloudflare-First Platform

**Date**: 2026-07-28
**Status**: Accepted
**Decision makers**: iSehat founder, architecture team

---

## Context

iSehat is a family health management platform serving users in Indonesia. The product requires:
- Low-latency user experience (health data should feel instant)
- AI integration (clinical copilot with safety runtime)
- Scalability (start small, scale to millions of users)
- Cost efficiency (bootstrapped startup, pay-per-use preferred)
- Strong security (health data, AI safety, webhook verification)
- A WhatsApp gateway (WhatsApp is the primary messaging platform in Indonesia)

The team evaluated several platform options: traditional cloud (AWS/GCP), serverless platforms (Vercel, Netlify), and Cloudflare's edge platform.

## Decision

iSehat is built entirely on the Cloudflare platform, using 14 distinct Cloudflare services. The architecture is edge-first, with a single VPS-based WhatsApp gateway connected via Cloudflare Tunnel.

**Cloudflare services used:**
1. Cloudflare Pages (3 frontend apps)
2. Pages Functions (API proxy)
3. Cloudflare Workers (5 backend workers)
4. D1 (SQLite at edge, shared + separate)
5. R2 (object storage)
6. Vectorize (AI memory)
7. AI Search (semantic search)
8. Workers AI (built-in AI models)
9. AI Gateway (model routing)
10. KV (config cache)
11. Durable Objects (stateful sessions, rate limiting)
12. Queues (async processing)
13. Cron Triggers (scheduled jobs)
14. Cloudflare Tunnel (VPS connectivity)

## Rationale

1. **Edge-first latency**: Cloudflare has 330+ edge locations, including multiple in Indonesia. User requests are handled at the nearest edge, sub-50ms for most users.
2. **Zero cold starts**: Workers run at edge with no cold-start penalty, unlike AWS Lambda or GCP Cloud Functions.
3. **Integrated AI services**: Workers AI, Vectorize, AI Gateway, and AI Search are built-in — no need for separate AI infrastructure.
4. **D1 SQLite at edge**: Relational database with read replicas, automatic backups, and SQLite familiarity.
5. **Cost efficiency**: Pay-per-request model. No idle server costs. No egress fees on R2.
6. **Security**: Automatic TLS, DDoS protection, WAF, bot management built-in.
7. **Developer experience**: Wrangler CLI, Git integration, preview deployments.
8. **WhatsApp Tunnel**: Cloudflare Tunnel allows the VPS to connect to edge without exposing a public IP.
9. **Single platform**: All services from one provider reduces integration complexity.

## Alternatives Considered

1. **AWS (Lambda + DynamoDB + S3 + Bedrock)** — Rejected: cold starts, higher cost at low scale, more integration complexity, no built-in edge SQLite.
2. **GCP (Cloud Functions + Firestore + Cloud Storage + Vertex AI)** — Rejected: cold starts, less Indonesia edge presence, no built-in vector store at edge.
3. **Vercel + Supabase + OpenAI** — Rejected: Vercel is frontend-focused, Supabase is not edge-native, OpenAI has latency from Indonesia.
4. **Cloudflare-first (chosen)** — Edge-native, integrated AI, low cost, strong Indonesia presence.
5. **Hybrid (Cloudflare + AWS)** — Rejected for now: adds complexity. Can be revisited if Cloudflare limitations are hit.

## Consequences

**Positive:**
- Sub-50ms latency for most Indonesian users.
- Zero cold starts for all Workers.
- Integrated AI stack (no separate AI infrastructure).
- Low cost at current scale (pay-per-request).
- Single platform for monitoring, billing, and deployment.
- WhatsApp VPS connects securely via Tunnel (no public IP).

**Negative:**
- Vendor lock-in to Cloudflare (D1, Vectorize, KV, Durable Objects are Cloudflare-specific).
- D1 is newer than traditional databases (fewer features, smaller community).
- Cloudflare Workers have execution time limits (may need optimization for complex AI flows).
- AI Gateway is relatively new (fewer features than dedicated AI routing services).
- The WhatsApp VPS is a single point of failure (stateful WhatsApp session).

**Mitigation for negatives:**
- Vendor lock-in: Architecture is modular; each Worker could be migrated independently if needed.
- D1 maturity: Schema is kept simple, migrations are tested, backups are automatic.
- Execution limits: AI processing is split across Workers (context assembly vs. model call vs. safety processing).
- AI Gateway: Fallback chain ensures resilience even if Gateway has issues.
- VPS SPOF: PM2 auto-restart, message queueing, session persistence. Multi-number architecture is a future option.

## Security Impact

- **Positive**: Automatic TLS, DDoS protection, WAF, no public IP for VPS, encrypted Service Bindings.
- **Residual**: D1 and Vectorize data is within Cloudflare's infrastructure (trusted provider, but not self-hosted).
- **Mitigation**: All data is encrypted at rest (Cloudflare-managed). Secrets are in Cloudflare Secrets (encrypted). No plaintext secrets in any storage.

## Review Condition

This ADR is reviewed when:
- Cloudflare pricing changes significantly.
- A competing platform offers materially better latency or cost for Indonesia.
- D1 or Vectorize limitations are hit at scale.
- The product needs to serve regions where Cloudflare has poor edge presence.
