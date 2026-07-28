# Public SRS — iSehat Software Requirements Specification

**Document purpose**: Define the software requirements for iSehat in a public-safe format.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, security reviewers, accelerator programs
**Scope**: System-level requirements across all nine components
**Out of scope**: Exact API specs, database schema, internal implementation, proprietary safety logic
**Assumptions**: Reader has read the [Public PRD](02_PUBLIC_PRD.md) and [Product Vision](01_PRODUCT_VISION.md)
**Related documents**: [Public PRD](02_PUBLIC_PRD.md), [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Security Model](09_SECURITY_MODEL.md)
**Founder confirmation items**: Quantitative performance targets, uptime SLAs

---

## 1. Purpose

This Software Requirements Specification (SRS) defines the system-level requirements for the iSehat family health management platform. It is written in a public-safe format that excludes implementation details, internal identifiers, and proprietary safety logic.

## 2. Scope

This SRS covers all nine components of iSehat:
- 3 frontend applications (public website, end-user PWA, content engine admin)
- 5 Cloudflare Workers (API gateway, AI orchestrator, jobs, webhooks, content backend)
- 1 VPS engine (WhatsApp Baileys)

## 3. Definitions

See [Glossary](18_GLOSSARY.md) for term definitions.

## 4. System Context

The system operates within the following context:

- **Users** access the application via a web browser (PWA) or messaging platforms (Telegram, WhatsApp)
- **Edge platform** (Cloudflare) handles all traffic, routing, and compute
- **Workers** process business logic, AI orchestration, and scheduled jobs
- **VPS** runs the WhatsApp Baileys engine, connected via Cloudflare Tunnel
- **Third-party services** provide AI, payments, email, and OAuth

## 5. Product Perspective

iSehat is a standalone product consisting of nine independently deployed components. It does not integrate with external EMR systems or hospital databases. It is self-contained within the Cloudflare ecosystem.

## 6. User Classes

| Class | Description | Access level |
|---|---|---|
| End user | Records health data, views dashboards, generates reports | Own data + linked family data (with consent) |
| Caregiver | Monitors a linked family member's health | Linked user data (with consent) |
| Admin | Manages users, roles, plans, configs, AI governance | Admin panel (requires admin role) |
| Content team | Manages marketing content via Content Engine | Content Engine admin (separate auth) |
| Public visitor | Browses the public website | Public pages only (no health data) |

## 7. Operating Environment

- **Edge**: Cloudflare global edge network
- **Frontend**: Cloudflare Pages (static build + Pages Function proxy)
- **Backend**: Cloudflare Workers (5 workers)
- **VPS**: Node.js + PM2 on a VPS, connected via Cloudflare Tunnel
- **Client**: Modern web browser (Chrome, Safari, Firefox, Edge) with PWA support
- **Messaging**: Telegram Bot API, WhatsApp (via Baileys)

## 8. Assumptions and Dependencies

See [PRD §Assumptions and Dependencies](02_PUBLIC_PRD.md#assumptions).

## 9. High-Level System Capabilities

1. Health measurement recording with AI Vision extraction
2. Deterministic rule-based severity interpretation
3. Dashboard visualisation (daily, weekly, monthly)
4. Doctor-ready report generation
5. Family and caregiver linking with consent
6. Telegram and WhatsApp integration
7. AI Clinical Copilot with 13-detector safety runtime
8. Content Engine for marketing content management
9. Admin panel with RBAC
10. PWA with offline shell

## 10. Functional Requirements

### Authentication

| ID | Requirement |
|---|---|
| SRS-FR-001 | The system shall provide email OTP registration and login |
| SRS-FR-002 | The system shall provide Google OAuth login |
| SRS-FR-003 | The system shall manage sessions via HTTP-only cookies |
| SRS-FR-004 | The system shall support password reset via email |

### Measurements

| ID | Requirement |
|---|---|
| SRS-FR-005 | The system shall accept manual measurement entry for all supported metrics |
| SRS-FR-006 | The system shall provide AI Vision extraction from device photos |
| SRS-FR-007 | The system shall require user verification before saving AI-extracted values |
| SRS-FR-008 | The system shall set a manual override flag when user edits AI values |
| SRS-FR-009 | The system shall apply deterministic severity rules from a medical rule engine |
| SRS-FR-010 | The system shall store measurement history with full metadata |

### Dashboards and Reports

| ID | Requirement |
|---|---|
| SRS-FR-011 | The system shall provide daily, weekly, and monthly dashboards |
| SRS-FR-012 | The system shall provide a Daily Health Hub with today's key metrics |
| SRS-FR-013 | The system shall generate doctor-ready reports with configurable date ranges |
| SRS-FR-014 | The system shall support report sharing via secure tokens |

### Tracking

| ID | Requirement |
|---|---|
| SRS-FR-015 | The system shall provide medication tracking with adherence logging |
| SRS-FR-016 | The system shall provide a fasting timer with start/stop |
| SRS-FR-017 | The system shall provide hydration tracking with configurable targets |
| SRS-FR-018 | The system shall provide symptom logging with red flag detection |
| SRS-FR-019 | The system shall provide menstrual cycle tracking with guardrails |

### Family and Caregiver

| ID | Requirement |
|---|---|
| SRS-FR-020 | The system shall support family linking via invitation with consent |
| SRS-FR-021 | The system shall provide a caregiver dashboard for linked users |
| SRS-FR-022 | The system shall support emergency contacts and alert notifications |

### Messaging Integration

| ID | Requirement |
|---|---|
| SRS-FR-023 | The system shall integrate with Telegram Bot API (17 commands) |
| SRS-FR-024 | The system shall integrate with WhatsApp via a VPS Baileys engine (in development) |
| SRS-FR-025 | The system shall support scheduled reminders via messaging platforms |

### AI Clinical Copilot

| ID | Requirement |
|---|---|
| SRS-FR-026 | The system shall provide AI clinical chat sessions (in development) |
| SRS-FR-027 | The system shall run 13 safety detectors on every AI medical output |
| SRS-FR-028 | The system shall support 3 operating modes (standard, proactive, super_aktif) |
| SRS-FR-029 | The system shall use deterministic templates for emergency guidance (no LLM) |
| SRS-FR-030 | The system shall provide first-aid protocol lookup (in development) |
| SRS-FR-031 | The system shall generate doctor handoff reports (in development) |

### Admin

| ID | Requirement |
|---|---|
| SRS-FR-032 | The system shall provide an admin panel with RBAC |
| SRS-FR-033 | The system shall log all admin mutations to an audit log table |
| SRS-FR-034 | The system shall support billing plans (Free, Premium, Family) |
| SRS-FR-035 | The system shall provide AI governance configuration |

## 11. Public Interface Requirements

| ID | Requirement |
|---|---|
| SRS-UI-001 | The public website shall be a static site accessible at the public domain |
| SRS-UI-002 | The end-user application shall be a PWA installable on mobile and desktop |
| SRS-UI-003 | The application shall support bilingual UI (Indonesian and English) |
| SRS-UI-004 | The application shall provide 3 accessibility modes |
| SRS-UI-005 | The application shall provide 3 theme options (light, warm, dark) |
| SRS-UI-006 | The Telegram bot shall respond to 17 commands |
| SRS-UI-007 | The WhatsApp companion shall respond to health queries (in development) |

## 12. Data Classification

| Class | Examples | Sensitivity |
|---|---|---|
| Public | Marketing content, blog articles, pricing | Low |
| User profile | Name, age, gender, height | Medium |
| Health measurement | BP, glucose, SpO2, temperature, weight | High |
| Symptom data | Symptom logs, red flag details | High |
| Cycle data | Period history, cycle analysis | High |
| Medication data | Medication names, schedules, logs | High |
| AI chat content | Clinical chat messages | High (encrypted) |
| WhatsApp messages | Inbound/outbound WhatsApp content | High |
| Vectorize memory | Per-user vector embeddings | High |
| Audit logs | Admin actions, model runs, safety flags | Medium |
| Secrets | API keys, tokens, encryption keys | Critical (never in D1 or code) |

## 13. Security Requirements

| ID | Requirement |
|---|---|
| SRS-SEC-001 | All sessions shall use HTTP-only cookies with SHA-256 hashing |
| SRS-SEC-002 | Sensitive data shall be encrypted at rest using AES-GCM |
| SRS-SEC-003 | Admin access shall require RBAC roles and permissions |
| SRS-SEC-004 | All admin mutations shall be logged to an audit log table |
| SRS-SEC-005 | Secrets shall be stored in Cloudflare Secrets, never in D1 or code |
| SRS-SEC-006 | Rate limiting shall prevent API abuse |
| SRS-SEC-007 | Webhook signatures shall be validated for all external integrations |
| SRS-SEC-008 | VPS tunnel shall be authenticated |

## 14. Privacy Requirements

| ID | Requirement |
|---|---|
| SRS-PRIV-001 | The public website shall not collect health data |
| SRS-PRIV-002 | Health data shall be stored in the protected application environment only |
| SRS-PRIV-003 | Caregiver access shall require explicit consent |
| SRS-PRIV-004 | Users shall be able to export their data as CSV |
| SRS-PRIV-005 | Users shall be able to delete their account and data |
| SRS-PRIV-006 | Data retention shall be enforced via scheduled cleanup jobs |
| SRS-PRIV-007 | AI clinical messages shall be encrypted |
| SRS-PRIV-008 | Vectorize memory namespace shall be server-derived |

## 15. Medical Safety Requirements

| ID | Requirement |
|---|---|
| SRS-SAFE-001 | 13 safety detectors shall run on every AI medical output |
| SRS-SAFE-002 | 6 safety decisions shall be supported |
| SRS-SAFE-003 | 3 operating modes shall control the AI boundary |
| SRS-SAFE-004 | Standard mode shall block diagnosis, prescription, dosage, and specialist claims |
| SRS-SAFE-005 | All modes shall block medication change suggestions |
| SRS-SAFE-006 | Emergency guidance shall use deterministic templates (no LLM) |
| SRS-SAFE-007 | Medical disclaimer shall always be present |
| SRS-SAFE-008 | Rule engine severity shall not be downgradable by AI |
| SRS-SAFE-009 | Cross-user data access shall be blocked |
| SRS-SAFE-010 | Sensitive data shall require consent before display |

## 16. Accessibility Requirements

| ID | Requirement |
|---|---|
| SRS-UI-008 | The system shall provide normal, senior, and high-contrast accessibility modes |
| SRS-UI-009 | Accessibility mode preference shall be persisted per user |
| SRS-UI-010 | Senior mode shall enlarge UI elements for elderly users |
| SRS-UI-011 | High-contrast mode shall improve readability |

## 17. Performance Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-001 | The application shall load within a reasonable time on a standard mobile connection |
| SRS-NFR-002 | AI Vision extraction shall complete within a reasonable timeout |
| SRS-NFR-003 | Dashboard rendering shall be responsive for typical data volumes |

> **Founder confirmation required**: Exact quantitative performance targets (e.g., p95 latency, load time) are not publicly disclosed.

## 18. Reliability and Availability Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-004 | The system shall degrade gracefully if an AI provider is unavailable (model fallback chain) |
| SRS-NFR-005 | The system shall continue core health logging if AI services are down |
| SRS-NFR-006 | Scheduled jobs shall retry on failure |

## 19. Maintainability Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-007 | Each of the nine components shall be independently deployable |
| SRS-NFR-008 | Database migrations shall be versioned and reversible |
| SRS-NFR-009 | Configuration shall be database-backed with environment variable fallback |

## 20. Observability Principles

- Model runs are logged with provider, model, status, fallback, and latency
- Safety flags are logged with detector, decision, and context
- Admin mutations are logged to an audit log table
- Worker health endpoints are available for monitoring

## 21. Backup and Recovery Principles

- Database backups are managed by Cloudflare D1
- Object storage (R2) provides durable storage for images and archives
- Scheduled retention jobs archive old data to R2 before deletion

## 22. Compatibility Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-010 | The PWA shall be compatible with Chrome, Safari, Firefox, and Edge |
| SRS-NFR-011 | The application shall function on both mobile and desktop browsers |
| SRS-NFR-012 | The offline shell shall support measurement recording without connectivity |

## 23. Localisation Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-013 | The system shall support Indonesian (id-ID) and English (en-US) |
| SRS-NFR-014 | All UI text shall be localised via an i18n system |
| SRS-NFR-015 | Date and time display shall use GMT+7 for the Indonesian market |

## 24. PWA Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-016 | The application shall be installable as a PWA |
| SRS-NFR-017 | A service worker shall provide an offline shell |
| SRS-NFR-018 | A manifest shall define the app as standalone display |
| SRS-NFR-019 | Offline measurements shall sync when connectivity is restored |

## 25. Testability Requirements

| ID | Requirement |
|---|---|
| SRS-NFR-020 | Unit tests shall cover business logic and safety detectors |
| SRS-NFR-021 | E2E tests shall cover critical user journeys (Sprint 1-6) |
| SRS-NFR-022 | Safety tests shall include 13 detectors x 5 vectors (65 tests) |
| SRS-NFR-023 | Prompt injection tests shall cover 100 adversarial cases |
| SRS-NFR-024 | Red flag tests shall cover 100 cases |

## 26. Acceptance Criteria

See [PRD §Launch Criteria](02_PUBLIC_PRD.md#launch-criteria).

## 27. PRD-SRS Traceability Matrix

| PRD ID | SRS ID | Description |
|---|---|---|
| PRD-FR-001 | SRS-FR-005 | Blood pressure recording |
| PRD-FR-010 | SRS-FR-006 | Device photo capture |
| PRD-FR-011 | SRS-FR-006 | AI value extraction |
| PRD-FR-012 | SRS-FR-007 | Value verification display |
| PRD-FR-013 | SRS-FR-007, SRS-FR-008 | Manual editing + override flag |
| PRD-FR-015 | SRS-FR-009 | Rule-based severity |
| PRD-FR-018 | SRS-FR-011 | Dashboards |
| PRD-FR-020 | SRS-FR-013 | Doctor-ready reports |
| PRD-FR-030 | SRS-FR-020 | Family linking |
| PRD-FR-035 | SRS-FR-023 | Telegram integration |
| PRD-FR-037 | SRS-FR-024 | WhatsApp integration |
| PRD-FR-039 | SRS-FR-026 | AI Clinical Copilot |
| PRD-SAFE-001 | SRS-SAFE-001 | 13 safety detectors |
| PRD-SAFE-003 | SRS-SAFE-003 | 3 operating modes |
| PRD-PRIV-001 | SRS-PRIV-001 | Public website no health data |
| PRD-PRIV-003 | SRS-PRIV-003 | Consent-based caregiver access |
| PRD-SEC-001 | SRS-SEC-001 | HTTP-only cookie auth |
| PRD-SEC-003 | SRS-SEC-006 | Rate limiting |
| PRD-ACC-001 | SRS-UI-008 | 3 accessibility modes |

## 28. Explicit Implementation Exclusions

This SRS explicitly excludes:
- Exact API endpoint paths and request/response formats
- Database table names, column names, and schema definitions
- Internal safety detector implementation logic
- Worker names, binding names, Durable Object class names
- Cloudflare account/database/bucket/queue/KV/Vectorize IDs
- Secrets and credentials
- Internal prompts and proprietary guardrail thresholds
- Private test datasets and safety test cases
