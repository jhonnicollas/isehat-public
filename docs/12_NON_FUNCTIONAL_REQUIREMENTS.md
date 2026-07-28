# Non-Functional Requirements

**Document purpose**: Define the non-functional requirements (quality attributes) for iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, architecture reviewers, accelerator programs
**Scope**: Performance, reliability, scalability, accessibility, i18n, observability
**Out of scope**: Functional requirements (see Public SRS), internal monitoring config
**Assumptions**: Reader has read [System Architecture](06_SYSTEM_ARCHITECTURE.md)
**Related documents**: [Public SRS](03_PUBLIC_SRS.md), [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Test Strategy](13_TEST_STRATEGY.md)
**Founder confirmation items**: Specific p95/p99 latency targets, uptime SLAs

---

## 1. Performance

### Latency Targets

```text
Clinical chat (p95):       < 2 seconds (end-to-end, including AI safety runtime)
Service Binding (p95):     < 50 milliseconds (Worker #1 → Worker #2 inter-worker call)
API endpoint (p95):        < 200 milliseconds (standard CRUD operations)
Static page load (p95):    < 1 second (public website, SSG + edge cache)
Vectorize query (p95):     < 100 milliseconds (similarity search)
WhatsApp round-trip:       < 5 seconds (message in → response out)
```

### Performance Testing

```text
Tool:                k6 (load testing scripts)
Scenarios:
  - Clinical chat load test (concurrent users, p95 measurement)
  - Service Binding latency test (inter-worker call timing)
  - API baseline test (CRUD operations under load)
  - Static page load test (edge cache hit rate)
Pass criteria:       p95 targets met, no error spikes, graceful degradation under stress
```

## 2. Reliability and Availability

```text
Deployment model:    Multi-region edge (Cloudflare global network)
D1:                  Read replicas + automatic failover
Vectorize:           Durable storage, automatic replication
R2:                  Durable storage, 11 nines durability
VPS (WhatsApp):      Single instance, PM2 auto-restart, Baileys session persisted

Failure modes:
  - Worker #2 (AI) down → graceful degradation (non-AI features work)
  - D1 down → 503 with retry guidance (durable, no data loss)
  - VPS down → messages queue at provider, resume on restart
  - Vectorize down → AI memory degrades (chat works without memory)
  - Tunnel down → messages queue, process on restore

Recovery:
  - Workers: automatic redeployment via Wrangler/Git integration
  - D1: automatic backups + point-in-time recovery
  - VPS: PM2 auto-restart + manual recovery for Baileys session
```

## 3. Scalability

```text
Workers:             Auto-scale with Cloudflare edge network (no config needed)
D1:                  Read replicas, automatic scaling
Vectorize:           Up to 10M vectors per index (per-user limit enforced)
Queues:              Scale with queue depth (auto-provisioned consumers)
Pages:               Edge-cached, infinite static scaling
VPS (WhatsApp):      Single instance (WhatsApp session is stateful)
                     → If scaling needed: multi-number architecture (future)
```

## 4. Accessibility

```text
Standards:           WCAG 2.1 AA target
Display modes:       3 modes (normal, senior, high-contrast)
  - Normal:          Standard font size, standard contrast
  - Senior:          Larger font size, simplified layout, higher contrast
  - High-contrast:   Maximum contrast, bold text, clear focus indicators
Keyboard navigation: All interactive elements keyboard-accessible
Screen reader:       Semantic HTML, ARIA labels where needed
Focus management:    Visible focus indicators, logical tab order
Color contrast:      Minimum 4.5:1 for body text, 3:1 for large text
Alt text:            All images have alt text
```

## 5. Internationalization (i18n)

```text
Supported languages:    Bahasa Indonesia (ID) + English (EN)
i18n system:            Custom translation function (t key, namespace-based)
Namespaces:             31 (auth, measurements, cycle, reports, chat, etc.)
Coverage policy:        All user-facing strings translated in both ID + EN
Missing key policy:     Fallback to ID if EN missing, logged for review
Date/time:              Locale-aware (Intl API)
Number/currency:        Locale-aware (Intl API)
Direction:              LTR (left-to-right) only
Testing:                Automated missing-key detection test (ID + EN)
```

## 6. Observability

```text
Logging:
  - Application logs:     Structured, written to D1 (audit, model runs, safety flags)
  - Archive:              Old logs archived to R2 via retention cron
  - Access:               Admin-only with audit trail

Monitoring:
  - Worker health:        Cloudflare dashboard + custom health endpoints
  - D1 health:            Cloudflare dashboard + query latency monitoring
  - VPS health:           PM2 monitoring + custom health endpoint
  - AI model health:      Model run log table (latency, success/failure, tokens)

Alerting:
  - Safety flag spike:    Monitored via safety flag log table
  - Error rate spike:     Cloudflare analytics + custom alerts
  - VPS down:             PM2 process monitor + tunnel health check
```

## 7. Security (Summary)

See [Security Model](09_SECURITY_MODEL.md) for full details.

```text
TLS:                  Automatic (Cloudflare)
Session:              HTTP-only cookie (SHA-256, AES-GCM)
Rate limiting:        Durable Objects (per-user, per-IP, per-endpoint)
RBAC:                 5 roles, deny-by-default
Secret management:    Cloudflare Secrets (never in source)
Webhook security:     Signature/secret verification on every webhook
Prompt injection:     100 adversarial test cases (0 bypasses required)
```

## 8. Data Privacy

See [Security Model](09_SECURITY_MODEL.md) §6 and [Data Flow](08_DATA_FLOW.md) §7.

```text
Consent model:        Registration + feature-level + sensitive data gate
Data subject rights:  Access, export, deletion, correction
Retention:            6 cron jobs (session, logs, safety flags, inactive users, vectors)
Sensitive data:       9 categories, consent-gated access
Cross-user:           Blocked by safety detector + namespace isolation
```

## 9. Browser and Device Support

```text
Desktop:
  - Chrome (latest 2 versions)
  - Firefox (latest 2 versions)
  - Safari (latest 2 versions)
  - Edge (latest 2 versions)

Mobile:
  - iOS Safari (latest 2 versions)
  - Android Chrome (latest 2 versions)
  - PWA installable on both iOS and Android

PWA features:
  - Service worker (offline shell)
  - Web manifest (installable, splash screen)
  - Push notifications (Web Push API, VAPID)

Progressive enhancement:
  - Core functionality works without JavaScript (public website, SSG)
  - App requires JavaScript (SPA, expected for dynamic app)
```

## 10. Build and Deployment

```text
Frontend:
  - Build:          Vite (app) / Astro (site) / Vite (content)
  - Deploy:         Cloudflare Pages (Git integration)
  - Preview:        Automatic preview deployments on PRs

Workers:
  - Build:          TypeScript → Wrangler bundle
  - Deploy:         Wrangler CLI or Git integration
  - Migrations:     D1 migration files, applied via Wrangler

VPS:
  - Build:          TypeScript → Node.js (tsc or tsx)
  - Deploy:          PM2 restart or Docker rebuild
  - Tunnel:          Cloudflare Tunnel daemon (cloudflared)

Type checking:       TypeScript strict mode (all components)
Linting:             ESLint (all components)
Testing:             Vitest + Playwright (frontend), Node.js native test (backend)
```
