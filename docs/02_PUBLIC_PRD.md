# Public PRD — iSehat Product Requirements Document

**Document purpose**: Define the product requirements for iSehat in a public-safe format.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Product reviewers, accelerator programs, partners
**Scope**: Product-level requirements across all nine components
**Out of scope**: Technical implementation, exact API specs, database schema, internal safety implementation
**Assumptions**: Reader has read the [Product Vision](01_PRODUCT_VISION.md)
**Related documents**: [Public SRS](03_PUBLIC_SRS.md), [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md), [AI Safety Model](10_AI_SAFETY.md)
**Founder confirmation items**: Quantitative success metrics, launch dates, partnership status

---

## Executive Summary

iSehat is a family health management platform that helps users record daily health measurements, visualise trends, generate doctor-ready reports, and share health status with family members or caregivers. It uses a rule-first, AI-assisted approach with 13 safety detectors and 3 operating modes to ensure AI never replaces professional medical care. The platform is built as nine independently deployed components on Cloudflare's edge platform.

## Background

Indonesia has a growing chronic disease burden (hypertension, diabetes) and a healthcare system where doctor visits are short and patients often arrive with unorganised data. iSehat was created to bridge this gap: give families a simple tool to record, structure, and share their health data.

## Product Problem

See [Product Vision §Problem Statement](01_PRODUCT_VISION.md#problem-statement).

## Product Opportunity

The opportunity is to build a health data layer for Indonesian families that:
- Works on any smartphone (PWA, installable, offline-capable)
- Supports WhatsApp for users who prefer messaging over apps
- Uses AI to reduce friction (device photo reading) while keeping humans in control
- Prepares structured data for doctor visits
- Enables remote caregiver monitoring

## Goals

1. Enable families to record health measurements in under 30 seconds
2. Generate doctor-ready reports that summarise trends in a readable format
3. Detect red flags deterministically and escalate appropriately
4. Provide AI-assisted guidance within strict safety boundaries
5. Enable consent-based family and caregiver access

## Non-goals

1. iSehat is not a telemedicine platform
2. iSehat is not a diagnostic device
3. iSehat does not prescribe medication
4. iSehat does not replace a doctor
5. iSehat is not an electronic medical record (EMR) system for hospitals
6. iSehat is not a fitness tracker (no step counting, no exercise tracking)

## Target Users and Personas

See [Product Vision §Target Users](01_PRODUCT_VISION.md#target-users).

## User Journeys

### Journey 1: Daily Blood Pressure Logging
1. User opens the app, selects "New Measurement"
2. Selects metric: Blood Pressure
3. Takes a photo of their blood pressure monitor
4. AI extracts systolic/diastolic values
5. User verifies values (can edit if needed)
6. Rule engine assigns severity (normal/elevated/critical)
7. User saves the measurement
8. Dashboard updates with the new reading and trend

### Journey 2: Doctor Visit Preparation
1. User opens the app, selects "Reports"
2. Selects "Doctor Report"
3. Chooses date range (e.g., last 30 days)
4. App generates a structured report with trends, averages, and red flags
5. User downloads or shares the report
6. User brings the report to their doctor visit

### Journey 3: Caregiver Monitoring
1. Elderly parent uses iSehat to log blood pressure daily
2. Adult child sends a family link request
3. Parent accepts (consent granted)
4. Adult child opens caregiver dashboard
5. Adult child sees parent's latest readings and trends
6. If a red flag is detected, adult child receives an alert

## Product Scope

Nine components (see [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md) for details):
- 3 frontend apps (public website, end-user PWA, content engine admin)
- 5 Cloudflare Workers (API gateway, AI orchestrator, jobs, webhooks, content backend)
- 1 VPS engine (WhatsApp Baileys)

## Capability Groups

1. Daily health recording
2. AI-assisted device reading
3. Manual verification
4. Rule-based interpretation
5. Dashboard and trends
6. Reports
7. Medication, fasting, hydration tracking
8. Symptoms and red flags
9. Cycle tracking
10. Family and caregiver
11. Emergency and alerts
12. Telegram and WhatsApp integration
13. AI Clinical Copilot
14. Admin and governance
15. Content Engine
16. Accessibility and PWA

## Functional Requirements

### Daily Health Recording

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-001 | Users can record blood pressure (systolic/diastolic) | P0 |
| PRD-FR-002 | Users can record blood glucose (fasting/post-meal) | P0 |
| PRD-FR-003 | Users can record SpO2 (oxygen saturation) | P0 |
| PRD-FR-004 | Users can record body temperature | P0 |
| PRD-FR-005 | Users can record body weight and BMI | P0 |
| PRD-FR-006 | Users can record uric acid | P1 |
| PRD-FR-007 | Users can record cholesterol | P1 |
| PRD-FR-008 | Each measurement includes timestamp, device, and notes | P0 |
| PRD-FR-009 | Users can view measurement history with filtering | P0 |

### AI-Assisted Device Reading

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-010 | Users can photograph a health device | P0 |
| PRD-FR-011 | AI extracts numeric values from the photo | P0 |
| PRD-FR-012 | Extracted values are displayed for user verification | P0 |
| PRD-FR-013 | User can edit any AI-extracted value before saving | P0 |
| PRD-FR-014 | Manual override flag is set when user edits a value | P0 |

### Rule-Based Interpretation

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-015 | Deterministic severity rules assign status (normal/elevated/critical) | P0 |
| PRD-FR-016 | Rule engine takes precedence over AI interpretation | P0 |
| PRD-FR-017 | Severity is displayed to the user with context | P0 |

### Dashboard and Reports

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-018 | Daily, weekly, and monthly dashboards are available | P0 |
| PRD-FR-019 | Daily Health Hub shows today's key metrics | P0 |
| PRD-FR-020 | Doctor-ready report can be generated with date range | P0 |
| PRD-FR-021 | Reports include trends, averages, and red flag history | P0 |
| PRD-FR-022 | Reports can be shared via a share token | P1 |

### Tracking Features

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-023 | Users can log medication and set medication schedules | P1 |
| PRD-FR-024 | Users can start and stop a fasting timer | P1 |
| PRD-FR-025 | Users can log water intake and set hydration targets | P1 |
| PRD-FR-026 | Users can log symptoms with a visual analogue scale | P1 |
| PRD-FR-027 | Symptom logging includes red flag detection | P0 |
| PRD-FR-028 | Users can track menstrual cycle with period history and calendar | P1 |
| PRD-FR-029 | Cycle tracking includes guardrails and analysis | P1 |

### Family and Caregiver

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-030 | Users can invite family members via link | P0 |
| PRD-FR-031 | Family linking requires explicit consent | P0 |
| PRD-FR-032 | Caregivers can view a dashboard of the linked user | P0 |
| PRD-FR-033 | Users can manage emergency contacts | P1 |
| PRD-FR-034 | Emergency alerts can notify emergency contacts | P1 |

### Telegram and WhatsApp

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-035 | Users can link their Telegram account | P1 |
| PRD-FR-036 | Telegram bot supports 17 commands for reminders and quick logging | P1 |
| PRD-FR-037 | Users can link their WhatsApp account (in development) | P2 |
| PRD-FR-038 | WhatsApp AI companion provides health guidance (in development) | P2 |

### AI Clinical Copilot

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-039 | AI Clinical Copilot chat sessions are available (in development) | P1 |
| PRD-FR-040 | First-aid protocol lookup is available (in development) | P1 |
| PRD-FR-041 | Emergency guidance uses deterministic templates (no LLM) | P0 |
| PRD-FR-042 | Doctor handoff report can be generated (in development) | P1 |

### Authentication and Billing

| ID | Requirement | Priority |
|---|---|---|
| PRD-FR-043 | Users can register with email OTP | P0 |
| PRD-FR-044 | Users can log in with Google OAuth | P0 |
| PRD-FR-045 | Session is managed via HTTP-only cookie | P0 |
| PRD-FR-046 | Three billing plans are available: Free, Premium, Family | P1 |
| PRD-FR-047 | Billing is processed via a third-party payment provider | P1 |

## Medical Safety Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRD-SAFE-001 | 13 safety detectors run on every AI medical output | P0 |
| PRD-SAFE-002 | 6 safety decisions are supported (allow, rewrite, block, flag, emergency, degrade) | P0 |
| PRD-SAFE-003 | 3 operating modes control AI boundary (standard, proactive, super_aktif) | P0 |
| PRD-SAFE-004 | Standard mode blocks final diagnosis, prescription, dosage, and specialist claims | P0 |
| PRD-SAFE-005 | All modes block medication change suggestions | P0 |
| PRD-SAFE-006 | Emergency uses deterministic templates (no LLM freeform) | P0 |
| PRD-SAFE-007 | Medical disclaimer is always present on AI output | P0 |
| PRD-SAFE-008 | Rule engine severity cannot be downgraded by AI | P0 |
| PRD-SAFE-009 | Cross-user data access is blocked | P0 |
| PRD-SAFE-010 | Sensitive data requires consent before display | P0 |
| PRD-SAFE-011 | Vectorize memory namespace is server-derived (user:{userId}), client cannot override | P0 |
| PRD-SAFE-012 | Operating mode changes require medical reviewer approval | P0 |

## Privacy Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRD-PRIV-001 | Public website collects no health data | P0 |
| PRD-PRIV-002 | Health data is stored in the protected application environment only | P0 |
| PRD-PRIV-003 | Caregiver access requires explicit consent | P0 |
| PRD-PRIV-004 | Sensitive data is encrypted at rest (AES-GCM) | P0 |
| PRD-PRIV-005 | Users can export their data as CSV | P1 |
| PRD-PRIV-006 | Users can delete their account and associated data | P0 |
| PRD-PRIV-007 | Data retention is enforced via scheduled cleanup jobs | P1 |
| PRD-PRIV-008 | AI clinical messages are encrypted | P0 |

## Security Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRD-SEC-001 | Authentication uses HTTP-only cookies with SHA-256 hashing | P0 |
| PRD-SEC-002 | RBAC controls admin access (roles, permissions) | P0 |
| PRD-SEC-003 | Rate limiting prevents API abuse | P0 |
| PRD-SEC-004 | Secrets are stored in Cloudflare Secrets, never in code or D1 | P0 |
| PRD-SEC-005 | Webhook signatures are validated (WhatsApp, Telegram, Xendit) | P0 |
| PRD-SEC-006 | VPS tunnel is authenticated | P0 |
| PRD-SEC-007 | Admin mutations are logged to an audit log table | P0 |
| PRD-SEC-008 | No plaintext secrets in D1, logs, API responses, or frontend bundles | P0 |

## Accessibility Requirements

| ID | Requirement | Priority |
|---|---|---|
| PRD-ACC-001 | 3 accessibility modes: normal, senior (large UI), high-contrast | P0 |
| PRD-ACC-002 | Theme preferences are persisted per user | P1 |
| PRD-ACC-003 | All UI text is bilingual (Indonesian and English) | P0 |
| PRD-ACC-004 | Senior mode enlarges UI elements for elderly users | P0 |
| PRD-ACC-005 | High-contrast mode improves readability for visually impaired users | P0 |

## Success Metric Categories

> **Founder confirmation required**: All quantitative targets are not publicly disclosed.

- Data capture rate (qualitative: are users logging regularly?)
- Report utilisation (qualitative: are reports being generated and used?)
- Family engagement (qualitative: are caregivers linked?)
- Safety event detection (qualitative: are red flags caught?)
- AI extraction accuracy (qualitative: do AI values match manual verification?)

## Assumptions

1. Users have a smartphone with a camera
2. Users have at least one home health device (BP monitor, glucometer, etc.)
3. Users have internet access (offline mode supports intermittent connectivity)
4. Users can read Indonesian or English

## Dependencies

- Cloudflare platform (Pages, Workers, D1, R2, Queues, Cron, AI, Vectorize, KV, DO, Tunnel)
- Third-party services (Telegram Bot API, WhatsApp, Xendit, Resend, Google OAuth)
- AI providers (Workers AI, AI Gateway, third-party AI provider)

## Constraints

1. No medical diagnosis, prescription, or medication dosage changes
2. Rule engine severity is authoritative (AI cannot override)
3. All AI medical output passes through 13-detector safety runtime
4. Vectorize namespace is server-derived
5. Cross-user data access is blocked

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| AI hallucination in medical output | 13-detector safety runtime + rule-first approach + manual verification |
| Prompt injection attacks | 100-case prompt injection test suite + safety runtime |
| Cross-user data leak | Cross-user leak detector + server-derived Vectorize namespace |
| Emergency red flag missed | 100-case red flag test suite + deterministic templates |
| Medication change suggestion | Medication change detector (blocks in all modes) |

## Launch Criteria

> **Founder confirmation required**: Exact launch criteria and dates are not publicly disclosed.

- All 283 safety tests pass
- Medical reviewer audits 200 random AI outputs
- Closed beta with 20-50 testers for 7 days with 0 critical incidents
- Full regression test suite passes
- Performance targets met (qualitative)

## Open Questions

1. What is the target user count for public launch? — Needs founder confirmation
2. What is the pricing for Premium and Family plans? — Needs founder confirmation
3. When will AI Clinical Copilot be enabled for all premium users? — Needs founder confirmation
4. What is the medical reviewer audit cadence? — Needs founder confirmation

## Public/Private Exclusions

This PRD excludes:
- Exact API endpoint paths
- Database table names and schema
- Internal safety detector implementation
- Worker names, binding names, Durable Object class names
- Cloudflare account/database/bucket/queue IDs
- Secrets and credentials
- User data

## Requirement Traceability

Each PRD requirement is traced to a Public SRS requirement in the [PRD-SRS Traceability Matrix](03_PUBLIC_SRS.md#prd-srs-traceability-matrix) within the SRS document.
