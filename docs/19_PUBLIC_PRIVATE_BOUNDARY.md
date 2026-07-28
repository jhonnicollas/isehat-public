# Public/Private Boundary

**Document purpose**: Define exactly what is public (in this repo) vs private (not in this repo) for iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-07-28
**Intended audience**: All reviewers, security reviewers, legal reviewers
**Scope**: Clear enumeration of what is and is not included in the public repository
**Out of scope**: Internal access control policies (see Security Model)
**Assumptions**: None
**Related documents**: [Security Model](09_SECURITY_MODEL.md), [ADR 0001 — Documentation-Only](adr/0001-documentation-only-repository.md), [ADR 0002 — Public/Private Boundary](adr/0002-public-private-boundary.md)

---

## 1. What IS in This Repository

### Documentation

```text
✅ Product vision and mission
✅ Public PRD (product requirements, high level)
✅ Public SRS (software requirements, system level)
✅ Product scope and nine-component overview
✅ Feature catalog with status
✅ System architecture (topology, request flow, data boundaries — public-safe)
✅ Technology stack (frameworks, languages, services — public-safe)
✅ Data flow (lifecycle, AI flow, boundaries — public-safe)
✅ Security model (approach, threat mitigation — public-safe)
✅ AI safety model (13 detectors, 3 modes, forbidden actions — public-safe)
✅ Cloudflare infrastructure (services used, strategy — public-safe)
✅ Non-functional requirements (performance targets, accessibility)
✅ Test strategy (test types, safety suite, release gate)
✅ Roadmap and status
✅ Demo and access guide
✅ Screenshot manifest
✅ Reviewer guide
✅ Glossary
✅ This boundary document
✅ Audit and compliance documentation
```

### Governance

```text
✅ README.md
✅ LICENSE.md (documentation license)
✅ NOTICE.md
✅ SECURITY.md (vulnerability reporting)
✅ CONTRIBUTING.md
✅ CODE_OF_CONDUCT.md
✅ CHANGELOG.md
✅ .gitignore
```

### Architecture Decisions

```text
✅ ADR 0001 — Documentation-Only Public Repository
✅ ADR 0002 — Public/Private Boundary
✅ ADR 0003 — Cloudflare-First Platform
✅ ADR 0004 — AI-Assisted, Rule-First Safety
```

### Asset Manifests

```text
✅ assets/brand/README.md (brand asset manifest)
✅ assets/diagrams/README.md (diagram manifest)
✅ assets/screenshots/README.md (screenshot manifest)
```

### GitHub Templates

```text
✅ .github/ISSUE_TEMPLATE/bug_report.md
✅ .github/ISSUE_TEMPLATE/feature_request.md
✅ .github/ISSUE_TEMPLATE/security_report.md
✅ .github/PULL_REQUEST_TEMPLATE.md
```

## 2. What is NOT in This Repository

### Source Code

```text
❌ Any source code file (.ts, .tsx, .js, .jsx, .astro, .css, .mjs)
❌ Any build output (dist/, build/, .astro/)
❌ Any configuration file (wrangler.toml, vite.config.ts, astro.config.mjs, tsconfig.json)
❌ Any package manifest (package.json, package-lock.json)
❌ Any migration SQL file
❌ Any test file
```

### Infrastructure Configuration

```text
❌ Cloudflare account ID
❌ Cloudflare zone ID
❌ Cloudflare API token
❌ D1 database ID or UUID
❌ R2 bucket name
❌ KV namespace ID
❌ Vectorize index ID
❌ Worker names (internal identifiers)
❌ Service binding names (internal identifiers)
❌ wrangler.toml contents
❌ Any Cloudflare dashboard configuration
```

### Secrets and Credentials

```text
❌ API keys (AI provider, Google OAuth, Xendit, email service)
❌ Database passwords
❌ Encryption keys
❌ Session signing keys
❌ Webhook secrets (WhatsApp, Telegram, Xendit)
❌ VAPID keys (public + private)
❌ .env files
❌ Any credential of any kind
```

### Internal Identifiers

```text
❌ Internal subdomain names (API, AI, cron, webhook, Baileys subdomains)
❌ Internal worker names
❌ Internal binding names (D1, R2, KV, Vectorize, AI, etc.)
❌ Internal table names (HL_* tables)
❌ Internal column names
❌ Internal endpoint paths
❌ Internal route names
❌ Internal feature codes
❌ Internal config keys
❌ Internal permission codes
❌ Internal prompt codes
```

### User Data

```text
❌ Any user personal data (names, emails, phone numbers)
❌ Any user health data (measurements, symptoms, cycle data)
❌ Any user AI chat history
❌ Any user session data
❌ Any user consent records
❌ Any audit log entries
❌ Any model run logs
❌ Any safety flag records
```

### Internal Documentation

```text
❌ Internal PRD documents (Sprint 1-6 detailed PRDs)
❌ Internal API contract documents
❌ Internal schema SQL files
❌ Internal safety runtime spec
❌ Internal prompt guardrail spec
❌ Internal Vectorize memory schema
❌ Internal data privacy consent matrix
❌ Internal WhatsApp architecture document
❌ Internal eval dataset spec
❌ Internal test plan
❌ Internal user stories
❌ Internal task plans
❌ Internal handoff documents
❌ Internal work logs
```

## 3. Public-Safe Representation Rules

```text
1. Worker names → "Worker #1" through "Worker #5" (never internal names)
2. Subdomains → "the API worker URL" (never the actual subdomain)
3. D1 databases → "shared D1" and "separate Content D1" (never the D1 UUID)
4. R2 buckets → "R2 object storage" (never the bucket name)
5. KV namespaces → "KV namespace" (never the namespace ID)
6. Vectorize → "Vectorize index" (never the index ID)
7. Table names → "audit log table", "model run log table" (never HL_* names)
8. Binding names → "D1 binding", "R2 binding" (never internal binding names)
9. Endpoint paths → "the API endpoint" (never the actual path)
10. Tech names → public names are fine (React, Hono, Astro, Baileys, PM2, Xendit, VAPID, k6)
```

## 4. Verification

```text
Automated scan:    This repository is scanned for internal identifiers before any push.
Scan checks for:
  - HL_* table names
  - Internal subdomain patterns
  - D1 UUID patterns (UUID format)
  - R2 bucket name patterns
  - KV namespace ID patterns
  - Cloudflare account/zone IDs
  - API key patterns (long alphanumeric strings)
  - .env file contents
  - Internal worker names
  - Internal binding names

If any internal identifier is found: the push is blocked.
```
