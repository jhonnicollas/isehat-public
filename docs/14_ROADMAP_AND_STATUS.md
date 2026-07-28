# Roadmap and Status

**Document purpose**: Describe the development roadmap, current status, and future plans for iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: All reviewers, investors, accelerator programs
**Scope**: Development phases, current status per feature, future roadmap
**Out of scope**: Exact internal task IDs, internal sprint tracking, team assignments
**Assumptions**: Reader has read [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md)
**Related documents**: [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md), [Product Vision](01_PRODUCT_VISION.md)
**Founder confirmation items**: Future roadmap priorities, beta timeline

---

## 1. Development Phases

iSehat has been developed through a phased approach, with each phase building on the previous one:

### Phase 1-5: Foundation (Sprints 1-5)

```text
Status: COMPLETE

Sprint 1: Core foundation
  - User registration + authentication (email/password)
  - Basic health measurement logging (blood pressure, blood sugar, weight)
  - Deterministic metric rules (severity, status)
  - D1 database schema (initial)
  - Cloudflare Workers deployment

Sprint 2: User experience
  - Dashboard UI (React SPA)
  - Trend visualization (charts, graphs)
  - i18n (ID + EN)
  - PWA support (service worker, manifest)
  - Accessibility modes (normal, senior, high-contrast)

Sprint 3: Family health
  - Family member management
  - Caregiver access (time-limited, permission-gated)
  - Shared measurements (with consent)
  - Doctor report generation (structured, PDF-ready)

Sprint 4: Cycle + lifestyle
  - Cycle tracking (period, ovulation, fertility window)
  - Calendar projection
  - Symptom logging
  - Overhydration guard (> 5000ml → safety event)
  - Cycle contraception guardrail (blocking UI)

Sprint 5: Platform + integrations
  - Google OAuth 2.0 sign-in
  - Email OTP verification
  - Web push notifications (VAPID)
  - Xendit payment integration (premium plans)
  - Telegram bot integration (reminders, hydration prompts)
  - Public website (Astro SSG, isehat.biz.id)
```

### Phase 6: AI Clinical Copilot (Sprint 6)

```text
Status: IN PROGRESS (Private Beta)

Sprint 6A: Foundation
  - D1 schema for AI tables (model runs, safety flags, audit logs)
  - Safety Runtime v2 (13 detectors, 6 decisions)
  - Service Binding (Worker #1 → Worker #2)
  - AI operating mode system (standard, proactive, super_aktif)
  - Feature flags (10 flags)
  - RBAC permissions (5 new)
  - Plan quota (10 features × 5 plans)
  - System configs (44 configs)

Sprint 6B: AI Platform
  - AI Gateway integration (model routing, caching, rate limiting)
  - Model router (primary → secondary → Workers AI fallback)
  - KV namespace for AI config cache
  - Prompt template versioning (6 prompt codes)

Sprint 6C: Vectorize Memory
  - Vectorize index (per-user namespaces, 768-dim embeddings)
  - Vector write pipeline (embed → store → namespace enforcement)
  - Vector query pipeline (similarity search, top-K retrieval)
  - Per-user limit enforcement
  - Vectorize-as-truth detector (prevent memory as clinical proof)

Sprint 6D: Context Package
  - Context assembly (user profile, measurements, symptoms, cycle, memory)
  - Context package API (server-side only, client cannot inject)
  - AI Search integration (semantic search over user context)

Sprint 6E: Web Runtime
  - Clinical chat UI (End-User App)
  - Chat history persistence
  - Graceful degradation (AI unavailable handling)
  - Disclaimer display (mandatory, non-skippable)
  - 11 answer type rendering

Sprint 6F: Emergency + Jobs
  - Emergency guidance engine (deterministic red-flag pre-check)
  - Emergency template system (no LLM freeform for emergencies)
  - First aid guidance
  - 6 cron retention jobs (session, logs, safety flags, users, vectors)
  - Queue consumers (async processing)

Sprint 6G: WhatsApp AI
  - Baileys WhatsApp gateway (VPS, PM2)
  - Cloudflare Tunnel (VPS → Worker #4)
  - Inbound message processing (webhook secret verification)
  - Outbound message sending (order preservation, deduplication)
  - WhatsApp AI companion (health chat via WhatsApp)

Sprint 6H: Governance
  - Admin panel (RBAC, audit logs, config management)
  - AI operating mode change governance (medical reviewer approval)
  - Consent management
  - Data retention enforcement

Sprint 6I: Hardening + Release Gate
  - Full safety test suite (283 tests)
  - Evaluation dataset (1000 cases)
  - Performance testing (k6)
  - Closed beta (20-50 testers)
  - Documentation finalization
  - Feature flag enable for premium users
```

## 2. Current Feature Status

| Feature | Status | Phase |
|---|---|---|
| User registration + auth | ✅ Live | Sprint 1 |
| Email/password login | ✅ Live | Sprint 1 |
| Google OAuth | ✅ Live | Sprint 5 |
| Email OTP | ✅ Live | Sprint 5 |
| Blood pressure tracking | ✅ Live | Sprint 1 |
| Blood sugar tracking | ✅ Live | Sprint 1 |
| Weight tracking | ✅ Live | Sprint 1 |
| Deterministic metric rules | ✅ Live | Sprint 1 |
| Trend visualization | ✅ Live | Sprint 2 |
| Family member management | ✅ Live | Sprint 3 |
| Caregiver access | ✅ Live | Sprint 3 |
| Doctor report export | ✅ Live | Sprint 3 |
| Cycle tracking | ✅ Live | Sprint 4 |
| Calendar projection | ✅ Live | Sprint 4 |
| Symptom logging | ✅ Live | Sprint 4 |
| i18n (ID + EN) | ✅ Live | Sprint 2 |
| PWA (offline shell) | ✅ Live | Sprint 2 |
| Accessibility modes | ✅ Live | Sprint 2 |
| Web push notifications | ✅ Live | Sprint 5 |
| Xendit payment (premium) | ✅ Live | Sprint 5 |
| Telegram bot | ✅ Live | Sprint 5 |
| Public website | ✅ Live | Sprint 5 |
| Content Engine (admin) | ✅ Live | Sprint 5 |
| AI Clinical Copilot | 🔨 Private Beta | Sprint 6 |
| 13-detector safety runtime | 🔨 In Progress | Sprint 6A |
| Vectorize AI memory | 🔨 In Progress | Sprint 6C |
| AI Search | 🔨 In Progress | Sprint 6D |
| Clinical chat UI | 🔨 In Progress | Sprint 6E |
| Emergency guidance | 🔨 In Progress | Sprint 6F |
| WhatsApp AI companion | 🔨 In Progress | Sprint 6G |
| Admin governance panel | 🔨 In Progress | Sprint 6H |
| Safety test suite (283) | 🔨 In Progress | Sprint 6I |
| Evaluation dataset (1000) | 🔨 In Progress | Sprint 6I |
| Closed beta | 📋 Planned | Sprint 6I |

## 3. Future Roadmap

### Near-term (post-Sprint 6)

```text
1. Closed beta expansion: 20 → 50 → 200 testers
2. Medical reviewer audit: 200 random AI outputs
3. Production enable: AI Clinical Copilot for premium users
4. Performance optimization: p95 latency tuning
5. i18n expansion: additional languages (beyond ID + EN)
```

### Mid-term

```text
6. WhatsApp Business API migration (if scale demands)
7. Additional measurement types (heart rate, SpO2, temperature)
8. Integration with wearable devices (if partnerships established)
9. Doctor portal (read-only patient data, with consent)
10. Multi-family household management
```

### Long-term

```text
11. Regional expansion (Southeast Asia)
12. Telemedicine integration (doctor appointment booking)
13. Pharmacy integration (prescription delivery, if regulatory approval)
14. Health insurance integration (data sharing with consent)
15. Public health analytics (anonymized, aggregated, opt-in)
```

## 4. Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| AI safety bypass | Low | Critical | 13-detector runtime, 283 safety tests, manual review |
| Cross-user data leak | Low | Critical | Namespace isolation, safety detector, automated test |
| WhatsApp VPS downtime | Medium | Medium | PM2 auto-restart, message queueing, session persistence |
| D1 performance at scale | Low | Medium | Read replicas, query optimization, caching |
| Regulatory change | Medium | High | Operating mode system (can restrict AI behavior), consent model |
| Model provider outage | Medium | Medium | AI Gateway fallback chain (3-tier) |
| Prompt injection attack | Medium | Critical | Input sanitization, injection detector, 100 adversarial tests |
