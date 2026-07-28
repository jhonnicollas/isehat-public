# Security Model

**Document purpose**: Describe the security architecture, threat model, and protective measures of iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Security reviewers, compliance reviewers, accelerator programs
**Scope**: Authentication, authorization, data protection, secret management, threat mitigation
**Out of scope**: Exact crypto parameters, internal key names, infrastructure config values
**Assumptions**: Reader has read [System Architecture](06_SYSTEM_ARCHITECTURE.md) and [Data Flow](08_DATA_FLOW.md)
**Related documents**: [System Architecture](06_SYSTEM_ARCHITECTURE.md), [AI Safety](10_AI_SAFETY.md), [Data Flow](08_DATA_FLOW.md)
**Founder confirmation items**: Specific crypto parameters, key rotation policy

---

## 1. Authentication

### Primary Authentication

```text
Method:              Email + password
Password hashing:    bcrypt (adaptive cost)
Session token:       HTTP-only cookie (SHA-256 hashed, AES-GCM encrypted)
Cookie attributes:   HttpOnly, Secure, SameSite (strict where applicable)
Session storage:     Server-side (D1), cookie contains encrypted reference
Session expiry:      Rolling expiry (refreshed on activity)
Session revocation:  Server-side invalidation (cookie becomes invalid)
```

### OAuth Authentication

```text
Provider:            Google OAuth 2.0
Flow:                Authorization code flow (server-side)
Token storage:       Access token NOT stored; refresh token encrypted in D1
Account linking:     Email-based linking (OAuth email must match account email)
```

### OTP Verification

```text
Channel:             Email
Use cases:           Registration verification, password reset, sensitive action confirmation
Token format:        Time-limited numeric code
Token storage:       Hashed in D1 with expiry timestamp
Rate limiting:       Per-email and per-IP rate limits enforced
```

### Admin Authentication

```text
Additional layer:    Admin role required for admin endpoints
Super admin:         Highest privilege level (operating mode changes, system config)
Audit:              All admin actions logged to audit log table
```

## 2. Authorization

### Role-Based Access Control (RBAC)

```text
Roles:
  - User:           Own data only
  - Family member:   Granted access by owner (per-data-type)
  - Caregiver:        Granted access by owner (per-data-type, time-limited)
  - Admin:            System administration (user management, config)
  - Super admin:      Full system control (operating modes, safety config)

Enforcement point:   Worker #1 (API) — every request checked before data access
Deny by default:     No access granted without explicit permission
Audit:              All access grants and denials logged
```

### Plan-Based Entitlements

```text
Plans:
  - Free:            Basic measurements, limited AI chats, limited history
  - Premium:         Full measurements, unlimited AI chats, full history, reports, WhatsApp

Entitlement check:   Every feature access checked against plan quota
Quota enforcement:   Per-feature, per-period limits (daily/monthly)
Overage handling:    Graceful denial with upgrade prompt
```

## 3. Data Protection

### Data in Transit

```text
All traffic:         HTTPS/TLS (Cloudflare automatic TLS)
Inter-worker:        Service Binding (encrypted, never leaves Cloudflare network)
VPS to Worker:       Cloudflare Tunnel (encrypted, authenticated)
WhatsApp to VPS:     WhatsApp end-to-end encryption (provider-level)
```

### Data at Rest

```text
D1:                  Cloudflare-managed encryption at rest
R2:                  Cloudflare-managed encryption at rest
Vectorize:           Cloudflare-managed encryption at rest
KV:                  Cloudflare-managed encryption at rest
VPS filesystem:      Baileys session state (OS-level permissions)
```

### Sensitive Data Handling

```text
Sensitive data categories (per Data Flow §7):
  - Symptom detail, red flag detail
  - Cycle, pregnancy, lactation, menopause
  - AI memory (Vectorize content)
  - Doctor report detail
  - Caregiver access details
  - WhatsApp message content
  - AI clinical chat content
  - Support/admin sensitive access

Access requires:
  - Owner access, OR
  - Explicit family permission, OR
  - Restricted admin permission + audit log entry

No plaintext sensitive data in:
  - Logs
  - API responses (unless explicitly authorized)
  - Frontend bundles
  - Test files
  - Database seeds
```

## 4. Secret Management

```text
Storage:             Cloudflare Secrets/Environment variables (encrypted at rest)
Access:              Workers access secrets via env bindings (never hardcoded)
D1 storage:          Only a 'configured' marker or env var NAME stored (never the value)
Frontend:            NO secrets in frontend bundles (verified by build audit)
Rotation:            Secrets rotated at provider dashboards; Workers updated via wrangler
Git:                 .env files in .gitignore; secrets never committed

Forbidden:
  - Hardcoded API keys, tokens, or passwords in source code
  - Secrets in D1, seed files, test files, or logs
  - Secrets in API responses or frontend bundles
  - .env files in version control
```

## 5. Threat Mitigation

### Common Web Vulnerabilities

```text
SQL injection:       Parameterized queries (D1 prepared statements)
XSS:                 React auto-escaping + Content Security Policy
CSRF:                SameSite cookies + origin validation
IDOR:                Row-level access control (owner check on every query)
Rate limiting:       Per-user, per-IP, per-endpoint rate limits (Durable Objects)
Prompt injection:    Input sanitization + injection detector (AI safety runtime)
```

### Cross-User Data Leakage

```text
Detection:           crossUserLeakDetector (AI safety runtime)
Enforcement:         Vectorize namespace = user:{userId} (server-derived)
Query scope:         All user-data queries scoped by authenticated userId
Test coverage:       Cross-user isolation test (0 leaks required)
```

### API Security

```text
Authentication:      Every API endpoint requires valid session (except public endpoints)
Rate limiting:        Durable Objects enforce per-user and per-IP limits
Input validation:    Server-side validation on every request (TypeScript types + runtime checks)
Output sanitization: No sensitive data in responses without explicit authorization
Error handling:      Generic error messages (no internal detail leakage)
```

### Webhook Security

```text
Verification:        Every webhook verifies signature/secret before processing
WhatsApp:            Webhook secret verification (HMAC or shared secret)
Telegram:            Telegram webhook secret verification
Xendit:              Xendit webhook signature verification
Trusted source:      WhatsApp Engine VPS is NOT trusted by default (secret verified)
```

## 6. Privacy and Consent

### Consent Model

```text
Registration:        User consents to data collection at registration
Feature-level:       Specific features (AI chat, WhatsApp, caregiver access) require opt-in
Sensitive data:      Additional consent gate before accessing sensitive data categories
Withdrawal:          User can withdraw consent at any time → data access revoked, retention triggered
```

### Data Subject Rights

```text
Access:              User can view all their data via the app
Export:              User can export their data (structured format)
Deletion:            User can request data deletion (processed via retention cron)
Correction:          User can edit their profile and measurement data
```

## 7. Audit and Accountability

```text
Audit log table:     All admin mutations, access grants, safety events, mode changes
Immutable:           Audit logs are append-only (no update/delete)
Retention:           Archived to R2 per retention schedule
Access:              Admin-only (with its own audit trail)
```

## 8. Security Testing

```text
Secret scan:         Automated scan for hardcoded secrets in source + bundles
Cross-user test:     0 leaks required (automated test)
Prompt injection:    100 adversarial cases (0 bypasses required)
RBAC test:           Every role × every endpoint (deny-by-default verification)
IDOR test:           Row-level access verification for every data type
Webhook auth:        Every webhook source verified (reject unsigned requests)
```
