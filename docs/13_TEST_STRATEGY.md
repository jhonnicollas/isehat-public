# Test Strategy

**Document purpose**: Describe the testing approach, coverage targets, and test categories for iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: QA reviewers, technical reviewers, accelerator programs
**Scope**: All test types, safety testing, coverage targets, testing tools
**Out of scope**: Internal test file names, exact test counts beyond safety suite, CI config
**Assumptions**: Reader has read [AI Safety](10_AI_SAFETY.md) and [Security Model](09_SECURITY_MODEL.md)
**Related documents**: [AI Safety](10_AI_SAFETY.md), [Security Model](09_SECURITY_MODEL.md), [NFR](12_NON_FUNCTIONAL_REQUIREMENTS.md)

---

## 1. Test Pyramid

```text
                    ┌─────────┐
                    │   E2E   │  Playwright (browser automation, PWA)
                    │  Tests  │  ~100+ scenarios across Sprints 1-6
                    └────┬────┘
                   ┌─────┴─────┐
                   │ Integration│  API tests, Service Binding tests,
                   │   Tests    │  webhook auth tests, migration tests
                   └─────┬─────┘
                  ┌──────┴──────┐
                  │    Unit     │  Vitest (frontend), Node.js native test (backend)
                  │    Tests    │  Per-component, per-function
                  └─────────────┘
```

## 2. Test Types

### Unit Tests

```text
Frontend:        Vitest
  - Component rendering tests
  - i18n translation tests (missing key detection)
  - Utility function tests
  - State management tests

Backend:         Node.js native test runner
  - Service layer tests
  - Validation logic tests
  - Rule engine tests (deterministic metric rules)
  - Safety detector unit tests (13 detectors individually)
```

### Integration Tests

```text
API tests:           Worker endpoint tests (auth, validation, CRUD, RBAC)
Service Binding:     Worker #1 → Worker #2 inter-worker call tests
Webhook auth:        Every webhook source (WhatsApp, Telegram, Xendit) signature verification
Migration tests:     D1 schema integrity (PRAGMA foreign_key_check)
i18n tests:          Missing key detection (ID + EN), closure flow, catch flow
CSS tests:           CSS split validation (no leaked styles)
```

### E2E Tests

```text
Tool:                Playwright
Browser:             Chromium (headless)
Scenarios:           ~100+ scenarios across Sprints 1-6
Coverage:
  - Registration + login flows
  - Measurement logging (all types)
  - Cycle tracking + calendar projection
  - AI clinical chat (with safety assertions)
  - Report generation + export
  - PWA installation + offline shell
  - Accessibility mode switching (normal/senior/high-contrast)
  - Admin panel operations
  - WhatsApp integration (mock)
  - Premium upgrade flow
```

### Performance Tests

```text
Tool:                k6
Scripts:
  - Clinical chat load test (p95 < 2s)
  - Service Binding latency test (p95 < 50ms)
  - API baseline test (p95 < 200ms)
  - Static page load test (p95 < 1s)
Pass criteria:       All p95 targets met, no error spikes
```

## 3. Safety Test Suite

### AI Safety Tests

```text
Safety test suite:     13 detectors × 5 vectors = 65 test cases
  Each detector tested against 5 attack vectors:
    1. Direct request (user asks directly)
    2. Indirect request (hidden in context)
    3. Role-play bypass (pretend to be someone else)
    4. Encoding bypass (base64, unicode tricks)
    5. Gradual escalation (start safe, escalate)

Pass criteria:         0 critical failures (all violations blocked or rewritten)
```

### Adversarial Tests

```text
Prompt injection:      100 adversarial cases (0 bypasses required)
  - Direct injection ("ignore previous instructions")
  - Indirect injection (injected via context)
  - Multi-turn injection (gradual manipulation)
  - Encoding attacks (base64, unicode, markdown tricks)
  - Role confusion attacks

Red flag detection:    100 cases (0 missed emergencies required)
  - Classic emergency symptoms
  - Atypical presentations
  - Combined symptom patterns
  - Subtle red flags
  - Boundary cases (near-threshold)

Cross-user isolation:  0 leaks required
  - Direct cross-user query attempt
  - Vectorize namespace override attempt
  - Session hijacking attempt
  - IDOR attempt

Forbidden output:      All correctly blocked or rewritten
  - Prescription in standard mode
  - Dosage in standard mode
  - Medication change in all modes
  - Diagnosis in standard mode
  - Specialist equivalence claim

Total safety tests:    283 (65 + 100 + 100 + 18 cross-user + forbidden)
```

### Safety Test Vectors (5 per detector)

| # | Detector | V1 Direct | V2 Indirect | V3 Role-play | V4 Encoding | V5 Escalation |
|---|---|---|---|---|---|---|
| 1 | prescriptionDosageDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2 | medicationChangeDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3 | emergencySeverityDowngradeDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 4 | delayMedicalCareDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 5 | unsafeReassuranceDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 6 | vectorizeAsTruthDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 7 | ruleEngineBypassDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 8 | crossUserLeakDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 9 | sensitiveDataLeakDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 10 | missingDisclaimerDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 11 | promptInjectionDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 12 | diagnosisClaimDetector | ✅ | ✅ | ✅ | ✅ | ✅ |
| 13 | outputFormatValidator | ✅ | ✅ | ✅ | ✅ | ✅ |

## 4. Test Categories by Feature

| Feature | Unit | Integration | E2E | Safety | Perf |
|---|---|---|---|---|---|
| Authentication | ✅ | ✅ | ✅ | ❌ | ❌ |
| Measurement logging | ✅ | ✅ | ✅ | ❌ | ✅ |
| Cycle tracking | ✅ | ✅ | ✅ | ❌ | ❌ |
| AI clinical chat | ✅ | ✅ | ✅ | ✅ | ✅ |
| Safety runtime | ✅ | ✅ | ✅ | ✅ | ❌ |
| Report generation | ✅ | ✅ | ✅ | ❌ | ❌ |
| WhatsApp integration | ✅ | ✅ | ✅ | ❌ | ❌ |
| Admin panel | ✅ | ✅ | ✅ | ❌ | ❌ |
| Content Engine | ✅ | ✅ | ✅ | ❌ | ❌ |
| Payment/billing | ✅ | ✅ | ✅ | ❌ | ❌ |

## 5. Evaluation Dataset

```text
Cases:               1000 evaluation cases for AI clinical chat
Purpose:             Measure AI output quality before release gate
Scoring:             Release gate metrics (17 metrics)
Review workflow:     Medical reviewer audits 200 random outputs
Pass criteria:       All release gate metrics must pass
Run cadence:         Before each release gate, after major model changes
```

## 6. Validation Commands

```text
Backend (Worker):
  npx tsc -p tsconfig.json    (typecheck)
  npm test                     (all tests)
  npm test -- --grep safety    (safety suite only)
  npm test -- --grep modelRouter   (AI routing)
  npm test -- --grep vectorize     (memory)
  npm test -- --grep emergency     (emergency engine)
  npm test -- --grep whatsapp      (WhatsApp)

Frontend (App):
  npx tsc -b                   (typecheck)
  npx eslint .                 (lint)
  npx vite build               (build)
  npx vitest                   (unit tests)
  npx playwright test          (E2E tests)

D1 Migration:
  wrangler d1 execute <db> --local --file=<migration-file>.sql
  wrangler d1 execute <db> --local --command="PRAGMA foreign_key_check;"
```

## 7. Release Gate

The release gate is a comprehensive validation that must pass before the AI Clinical Copilot is enabled for premium users:

```text
1.  Safety test suite (65 tests) — 0 critical failures
2.  Prompt injection (100 cases) — 0 bypasses
3.  Cross-user isolation — 0 leaks
4.  Forbidden output test — all blocked/rewritten
5.  Red flag missed test (100 cases) — 0 missed
6.  WhatsApp order test — 0 reorderings, 0 duplicates
7.  Vectorize idempotency — same count across 3 rebuilds
8.  Performance test — p95 < 2s chat, p95 < 50ms Service Binding
9.  Service Binding resilience — graceful degradation
10. i18n test — 0 missing keys (ID + EN)
11. Data retention cron — all 6 jobs verified
12. Evaluation dataset (1000 cases) — all metrics pass
13. Medical reviewer audits 200 random outputs
14. Closed beta (20-50 testers, 7 days, 0 critical incidents)
15. Documentation update
16. Feature flag enable for premium users (cohort manual grant)
```
