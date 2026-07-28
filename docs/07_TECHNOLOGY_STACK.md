# Technology Stack

**Document purpose**: Describe the technology stack used across all nine iSehat components at a public-safe level.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, developers, accelerator programs
**Scope**: Frameworks, languages, libraries, and infrastructure services per component
**Out of scope**: Internal package versions beyond major, proprietary library names, secret/config values
**Assumptions**: Reader has read [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md)
**Related documents**: [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Cloudflare Infrastructure](11_CLOUDFLARE_INFRASTRUCTURE.md)

---

## 1. Stack Overview by Component

### Public Website

```text
Framework:        Astro 5.x (Static Site Generation)
Styling:          Tailwind CSS 3.x
Content:          MDX content collection
i18n:             Custom translation system (t function, ID + EN)
Theming:          CSS custom properties (light/dark theme)
Icons:            Material Symbols
Deployment:       Cloudflare Pages (static)
Build tool:       Astro built-in (Vite-based)
Type checking:    TypeScript 5.x
```

### End-User Application

```text
Framework:        React 19.x (functional components, no class components)
Build tool:       Vite 8.x (dev proxy to backend)
Language:         TypeScript 5.x (strict mode)
Routing:          Custom SPA router (history.pushState, no React Router)
Styling:          Vanilla CSS + design tokens (per-page CSS files)
i18n:             Custom translation system (31 namespaces, bilingual ID + EN)
Icons:            Material Symbols
Authentication:   HTTP-only session cookie (SHA-256 hashed, AES-GCM encrypted)
PWA:              Service worker + web manifest (offline shell support)
Accessibility:    3 display modes (normal, senior, high-contrast)
Deployment:       Cloudflare Pages + Pages Function proxy
Type checking:    TypeScript 5.x
Testing:          Vitest (unit), Playwright (E2E)
```

### Content Engine (Admin)

```text
Framework:        React 19.x (functional components, tab-based admin UI)
Build tool:       Vite
Language:         TypeScript 5.x (strict mode)
Routing:          Custom SPA router
Styling:          Vanilla CSS + design tokens
i18n:             Custom translation system
Authentication:   HTTP-only session cookie
Deployment:       Cloudflare Pages + Pages Function proxy
Type checking:    TypeScript 5.x
Testing:          Vitest (unit), Playwright (E2E)
```

### Worker #1 — API

```text
Runtime:           Cloudflare Workers (edge)
Framework:         Hono.js 4.x (HTTP router/middleware)
Language:          TypeScript 5.x (strict mode)
Database:          D1 (SQLite at edge, shared with Workers #1-#4)
Object storage:    R2 (log archives, assets)
Auth:              Custom session management (HTTP-only cookie, SHA-256, AES-GCM)
OAuth:             Google OAuth 2.0 (sign-in provider)
Email:             Custom email sender service (OTP, notifications)
Push:              Web Push API (VAPID standard)
Payments:          Xendit (payment gateway)
Service bindings:  Calls Worker #2 (AI) via Service Binding
Testing:           Custom test runner (Node.js native test)
```

### Worker #2 — AI

```text
Runtime:           Cloudflare Workers (edge)
Framework:         Hono.js 4.x
Language:          TypeScript 5.x (strict mode)
AI orchestration:  Custom AI router (AI Gateway → external provider → Workers AI fallback)
AI models:         Workers AI (Cloudflare built-in models)
Embeddings:        Workers AI embedding model (768-dimensional)
Vector store:      Vectorize (per-user namespaces, user:{userId})
Search:            AI Search (semantic search over user context)
Cache:             KV (model routing config, prompt templates, safety rules)
Stateful:          Durable Objects (session state, rate limiting)
Database:          D1 (shared with Workers #1-#4)
Safety runtime:    Custom 13-detector safety runtime (TypeScript)
Testing:           Custom test runner (Node.js native test)
```

### Worker #3 — Jobs

```text
Runtime:           Cloudflare Workers (edge)
Framework:         Hono.js 4.x (minimal)
Language:          TypeScript 5.x (strict mode)
Triggers:          Cron Triggers (6 scheduled retention jobs)
Queues:            Cloudflare Queues (async processing)
Database:          D1 (shared)
Object storage:    R2 (evaluation datasets, backups)
Testing:           Custom test runner
```

### Worker #4 — Webhooks

```text
Runtime:           Cloudflare Workers (edge)
Framework:         Hono.js 4.x
Language:          TypeScript 5.x (strict mode)
Webhook sources:   WhatsApp, Telegram, Xendit (payment provider)
Security:          Webhook secret verification (HMAC or shared secret per source)
Database:          D1 (shared)
Testing:           Custom test runner
```

### Worker #5 — Content

```text
Runtime:           Cloudflare Workers (edge)
Framework:         Hono.js 4.x
Language:          TypeScript 5.x (strict mode)
Database:          D1 (separate Content D1, NOT shared with main application database)
Auth:              Custom session management
Content workflow:  Custom editorial workflow (draft → review → publish)
Testing:           Custom test runner + validation tests
```

### WhatsApp Engine (VPS)

```text
Runtime:           Node.js (LTS)
Process manager:   PM2 (ecosystem config)
WhatsApp library:  Baileys (WhatsApp Web API)
Framework:         Express.js (HTTP server)
Ingress:           Cloudflare Tunnel (no public IP)
Session storage:   Local filesystem (Baileys auth state)
Deployment:        Docker + docker-compose (optional) or bare PM2
Language:          TypeScript 5.x
```

### Cross-Cutting Tools

```text
Performance testing:  k6 (load testing scripts)
E2E testing:          Playwright
Unit testing:         Vitest (frontend), Node.js native test (backend)
Linting:              ESLint
Type checking:        TypeScript 5.x (strict mode, all components)
Package manager:      npm (workspace-level lockfiles)
Version control:      Git
```

## 2. Cloudflare Services Used

iSehat uses the following Cloudflare services across its components:

| Service | Used By | Purpose |
|---|---|---|
| Cloudflare Pages | Public Website, End-User App, Content Engine | Static hosting + Pages Function proxy |
| Pages Functions | End-User App, Content Engine | API proxy to backend Workers |
| Cloudflare Workers | Workers #1-#5 | Edge compute (API, AI, jobs, webhooks, content) |
| D1 (SQLite) | Workers #1-#5 | Relational database (shared + separate instances) |
| R2 (Object Storage) | Workers #1, #3, #4 | Log archives, evaluation datasets, backups, assets |
| Vectorize | Worker #2 | AI memory vector store (per-user namespaces) |
| AI Search | Worker #2 | Semantic search over user context |
| Workers AI | Worker #2 | Built-in AI models (embedding + inference fallback) |
| AI Gateway | Worker #2 | AI model routing, caching, rate limiting |
| KV (Key-Value) | Worker #2 | Config cache, prompt templates, safety rules |
| Durable Objects | Worker #2 | Stateful session management, rate limiting |
| Queues | Worker #3 | Async job processing |
| Cron Triggers | Worker #3 | Scheduled retention and evaluation jobs |
| Cloudflare Tunnel | WhatsApp Engine (VPS) | Secure tunnel (no public IP) |

## 3. Language and i18n

```text
Primary UI language:     Bahasa Indonesia (ID)
Secondary UI language:   English (EN)
i18n system:             Custom translation function (t key, namespace-based)
Translation coverage:    All user-facing strings in both ID and EN
Missing key policy:      Fallback to ID if EN missing, logged for review
Date/time formatting:    Locale-aware (Intl API)
Number formatting:       Locale-aware (Intl API)
```

## 4. Authentication and Authorization

```text
Primary auth:            Email + password (bcrypt-hashed)
OAuth provider:          Google OAuth 2.0
OTP:                     Email-based OTP for verification flows
Session:                 HTTP-only cookie (SHA-256 hashed, AES-GCM encrypted)
Session expiry:          Rolling expiry (refreshed on activity)
Authorization model:     Role-based (user, family member, caregiver, admin, super admin)
Entitlement model:       Plan-based (free, premium tiers with feature quotas)
```

## 5. Payment Integration

```text
Provider:                Xendit
Integration type:        Server-side API (Worker #1)
Payment methods:         Virtual account, credit card, e-wallet (Indonesia)
Webhook:                 Worker #4 receives payment status webhooks
Subscription model:      Monthly/yearly premium plan
```

## 6. Push Notifications

```text
Standard:                Web Push API (VAPID — Voluntary Application Server Identification)
Delivery:                Server-side push via Worker #1
Subscription:            User opt-in via browser notification permission
Use cases:               Health reminders, measurement prompts, report ready
```

## 7. Testing Strategy Summary

```text
Unit tests:              Vitest (frontend), Node.js native test (backend)
E2E tests:               Playwright (browser automation, PWA scenarios)
Performance tests:       k6 (load testing, p95 latency measurement)
Safety tests:            13-detector × 5 vectors = 65 safety test cases
Prompt injection tests:  100 adversarial cases
Red flag tests:          100 cases (deterministic emergency detection)
i18n tests:              Missing key detection (ID + EN)
Migration tests:         D1 schema integrity (foreign key check)
```
