# Audit and Compliance

**Document purpose**: Document the audit approach, compliance considerations, and evidence trail for iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-07-28
**Intended audience**: Compliance reviewers, security auditors, accelerator programs
**Scope**: Audit logging, compliance posture, data privacy, medical safety governance
**Out of scope**: Internal audit log contents, internal compliance certifications
**Assumptions**: Reader has read [Security Model](09_SECURITY_MODEL.md) and [AI Safety](10_AI_SAFETY.md)
**Related documents**: [Security Model](09_SECURITY_MODEL.md), [AI Safety](10_AI_SAFETY.md), [Data Flow](08_DATA_FLOW.md)

---

## 1. Audit Logging

### What is Audited

```text
1. Admin mutations:        Every admin action (user management, config changes)
2. Access grants:          Every family/caregiver access grant or denial
3. Safety events:          Every emergency detection, safety flag, mode change
4. AI operating mode change: Logged with action = aiOperatingModeChanged
5. AI model runs:          Every AI call (model, latency, tokens, success/failure, safety decision)
6. Safety flag events:     Every safety detector violation (block, rewrite, flag)
7. Webhook events:         Every webhook received and processed
8. Data retention jobs:    Every cron job execution
9. Authentication events:  Login, logout, password reset, OAuth link
10. Consent changes:       Every consent grant or withdrawal
```

### Audit Log Properties

```text
Storage:      D1 (structured, queryable)
Immutability: Append-only (no UPDATE or DELETE)
Retention:    Archived to R2 per retention schedule
Access:       Admin-only (with its own audit trail — meta-audit)
Integrity:    Row-level checksum (tamper detection)
```

## 2. Data Privacy Compliance

### Principles

```text
1. Data ownership:       User owns their data. iSehat is a custodian.
2. Consent-based access: No data shared without explicit user consent.
3. Minimal collection:   Only data necessary for the product is collected.
4. Purpose limitation:   Data used only for the stated purpose (health management).
5. Retention:            Data retained only as long as needed, then archived/deleted.
6. Right to access:      User can view all their data.
7. Right to export:      User can export their data in structured format.
8. Right to deletion:    User can request data deletion (processed via retention cron).
9. Right to correction:  User can edit their profile and measurement data.
```

### Sensitive Data Categories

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

Each category requires: explicit consent + audit log entry on access.
```

### Cross-User Isolation

```text
Vectorize:     Per-user namespace (user:{userId}, server-derived, unoverrideable)
D1 queries:    All user-data queries scoped by authenticated userId
Safety runtime: crossUserLeakDetector blocks any cross-user data in AI output
Testing:       Automated cross-user isolation test (0 leaks required)
```

## 3. Medical Safety Governance

### AI Operating Mode Governance

```text
Mode values:        standard (default), proactive, super_aktif
Change authority:   Super Admin only
Change approval:    Medical reviewer approval required (if configured)
Change logging:     audit log table (action = aiOperatingModeChanged)
Change effect:      Not instantaneous — governance workflow enforced
```

### Safety Runtime Enforcement

```text
Coverage:           Every AI medical output (no bypass path)
Detectors:          13 detectors (always active, cannot be disabled)
Disclaimer:         Mandatory on every output (non-skippable)
Rule engine:        Primary source of severity (AI cannot downgrade)
Emergency:          Template only (no LLM freeform for emergencies)
```

### Medical Reviewer Involvement

```text
Release gate:       Medical reviewer audits 200 random AI outputs
Mode change:        Medical reviewer approval (if configured)
Safety incidents:   Medical reviewer reviews flagged outputs
Evaluation:         Medical reviewer involved in eval dataset scoring
```

## 4. Security Compliance

### Secret Management

```text
Storage:     Cloudflare Secrets (encrypted at rest)
Source code: Never hardcoded (verified by automated scan)
Frontend:   Never in bundles (verified by build audit)
D1:         Only 'configured' marker or env var name stored
Logs:       Never in log output
Tests:      Never in test files
Git:        .env in .gitignore, secrets never committed
```

### Access Control

```text
RBAC:               5 roles (user, family, caregiver, admin, super admin)
Deny-by-default:    No access without explicit permission
Plan entitlements:  Feature access gated by plan (free, premium)
Rate limiting:      Per-user, per-IP, per-endpoint (Durable Objects)
```

### Webhook Security

```text
Verification:       Every webhook verifies signature/secret
WhatsApp:           Webhook secret verification (HMAC or shared secret)
Telegram:           Telegram webhook secret verification
Xendit:             Xendit webhook signature verification
VPS trust:          WhatsApp Engine VPS NOT trusted by default
```

## 5. Testing and Validation

### Safety Test Suite

```text
Safety tests:       13 detectors × 5 vectors = 65 test cases
Prompt injection:   100 adversarial cases (0 bypasses required)
Red flag tests:     100 cases (0 missed required)
Cross-user:         0 leaks required
Forbidden output:   All correctly blocked/rewritten
Total safety tests: 283
```

### Evaluation Dataset

```text
Cases:              1000 evaluation cases
Scoring:            17 release gate metrics
Review:             Medical reviewer audits 200 random outputs
Pass criteria:      All release gate metrics must pass
```

### Release Gate

```text
16-step validation process before AI is enabled for premium users:
  1-5.   Safety suite, injection, isolation, forbidden output, red flags
  6-7.   WhatsApp order, Vectorize idempotency
  8-9.   Performance, Service Binding resilience
  10-11. i18n, retention crons
  12-13. Eval dataset, medical reviewer audit
  14.    Closed beta (20-50 testers, 7 days, 0 critical incidents)
  15.    Documentation update
  16.    Feature flag enable (cohort manual grant)
```

## 6. Data Retention

```text
6 cron jobs (Worker #3):
  1. Expired session cleanup
  2. Old audit log archival → R2
  3. Old model run log archival → R2
  4. Stale safety flag cleanup
  5. Inactive user data archival
  6. Vectorize memory pruning (per-user limit enforcement)

Each job logs execution to audit log table.
```

## 7. Compliance Posture Summary

| Area | Status | Evidence |
|---|---|---|
| Data ownership | ✅ Enforced | User can access, export, delete all data |
| Consent management | ✅ Enforced | Registration + feature-level + sensitive data gates |
| Cross-user isolation | ✅ Enforced | Namespace isolation + safety detector + automated test |
| Secret management | ✅ Enforced | Cloudflare Secrets, never in source, automated scan |
| RBAC | ✅ Enforced | 5 roles, deny-by-default, audit logged |
| AI safety | ✅ Enforced | 13 detectors, 3 modes, 283 tests, medical reviewer |
| Medical disclaimer | ✅ Enforced | Mandatory, non-skippable, detector-verified |
| Emergency handling | ✅ Enforced | Template only, no LLM freeform, deterministic pre-check |
| Audit logging | ✅ Enforced | Append-only, 10 event types, R2 archival |
| Data retention | ✅ Enforced | 6 cron jobs, per-user vector pruning |
| Webhook security | ✅ Enforced | Every source verified, VPS not trusted |
| Rate limiting | ✅ Enforced | Durable Objects, per-user/IP/endpoint |
| Release gate | 🔨 In Progress | 16-step validation, closed beta pending |
