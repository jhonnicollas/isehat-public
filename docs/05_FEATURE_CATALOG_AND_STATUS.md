# Feature Catalog and Status

**Document purpose**: Provide a complete capability catalog with current status for each feature.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: All reviewers
**Scope**: All user-facing capabilities across all nine components
**Out of scope**: Internal implementation details, exact API endpoints
**Assumptions**: Feature status is verified from READMEs, feature flags, and sprint documentation
**Related documents**: [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md), [Roadmap and Status](14_ROADMAP_AND_STATUS.md)
**Founder confirmation items**: Exact status of some features may need founder verification

---

## Status Definitions

| Status | Meaning |
|---|---|
| Live | Feature is operational and can be demonstrated now |
| Private Beta | Feature is available to limited testers |
| In Active Development | Feature is being built but not yet available |
| Planned | Feature is on the roadmap but not started |
| Needs Founder Confirmation | Status could not be verified from available documentation |

---

## Daily Health Recording

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-001 | Blood pressure recording | Core Web App | Log systolic/diastolic with timestamp | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |
| FEAT-002 | Blood glucose recording | Core Web App | Log fasting/post-meal glucose | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |
| FEAT-003 | SpO2 recording | Core Web App | Log oxygen saturation | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |
| FEAT-004 | Body temperature recording | Core Web App | Log temperature | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |
| FEAT-005 | Body weight and BMI | Core Web App | Log weight, auto-calculate BMI | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-006 | Uric acid recording | Core Web App | Log uric acid levels | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |
| FEAT-007 | Cholesterol recording | Core Web App | Log cholesterol levels | Private Beta | Evidence not yet prepared | Rule-based severity | 2026-07-28 |

## AI-Assisted Device Reading

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-010 | AI Vision extraction | Core Web App + Worker #1 | Photograph device, AI reads values | Private Beta | Evidence not yet prepared | Manual verification required | 2026-07-28 |
| FEAT-011 | Manual verification | Core Web App | User confirms/edits AI values before saving | Private Beta | Evidence not yet prepared | Manual override flag | 2026-07-28 |
| FEAT-012 | Manual override | Core Web App | User can edit any AI-extracted value | Private Beta | Evidence not yet prepared | Flag set on edit | 2026-07-28 |

## Rule-Based Interpretation

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-015 | Deterministic severity rules | Worker #1 | Assigns normal/elevated/critical status | Live | Evidence not yet prepared | Rule engine is authoritative | 2026-07-28 |

## Dashboard and Trends

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-018 | Daily dashboard | Core Web App | Today's measurements at a glance | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-019 | Weekly dashboard | Core Web App | 7-day trend view | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-020 | Monthly dashboard | Core Web App | 30-day summary | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-021 | Daily Health Hub | Core Web App | Unified daily health overview | Private Beta | Evidence not yet prepared | None | 2026-07-28 |

## Reports

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-022 | Daily report | Core Web App | Single-day report | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-023 | Weekly report | Core Web App | 7-day report | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-024 | Monthly report | Core Web App | 30-day report | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-025 | Doctor-ready report | Core Web App | Structured PDF-ready report for doctor visits | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-026 | Report sharing | Core Web App | Share report via secure token | Private Beta | Evidence not yet prepared | Token-based access | 2026-07-28 |

## Tracking Features

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-028 | Medication tracking | Core Web App | Log medications and schedules | Private Beta | Evidence not yet prepared | AI never suggests med changes | 2026-07-28 |
| FEAT-029 | Medication adherence | Core Web App | Track adherence over time | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-030 | Fasting timer | Core Web App | Start/stop fasting sessions | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-031 | Hydration tracker | Core Web App | Log water intake, set targets | Private Beta | Evidence not yet prepared | Overhydration guardrail | 2026-07-28 |
| FEAT-032 | Symptom log | Core Web App | Log symptoms with VAS scale | Private Beta | Evidence not yet prepared | Red flag detection | 2026-07-28 |
| FEAT-033 | Cycle tracking | Core Web App | Period history, calendar, analysis | Private Beta | Evidence not yet prepared | Guardrails + consent | 2026-07-28 |

## Family and Caregiver

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-035 | Family linking | Core Web App + Worker #1 | Link family members | Private Beta | Evidence not yet prepared | Consent required | 2026-07-28 |
| FEAT-036 | Caregiver dashboard | Core Web App | Monitor linked user remotely | Private Beta | Evidence not yet prepared | Consent-based access | 2026-07-28 |
| FEAT-037 | Emergency contacts | Core Web App | Manage emergency contacts | Private Beta | Evidence not yet prepared | Deterministic alerts | 2026-07-28 |

## Messaging Integration

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-040 | Telegram bot | Worker #1 + Worker #3 | 17 commands for reminders and logging | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-041 | WhatsApp linking | Worker #1 + Worker #4 + WhatsApp Engine | Link WhatsApp account | In Active Development | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-042 | WhatsApp AI companion | Worker #2 + WhatsApp Engine | AI health guidance via WhatsApp | In Active Development | Evidence not yet prepared | 13-detector safety runtime | 2026-07-28 |

## AI Clinical Copilot

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-045 | Clinical chat sessions | Worker #2 | AI-assisted clinical conversation | In Active Development | Evidence not yet prepared | 13 detectors, 3 modes | 2026-07-28 |
| FEAT-046 | First-aid protocol lookup | Worker #2 | Quick first-aid guidance | In Active Development | Evidence not yet prepared | Deterministic templates | 2026-07-28 |
| FEAT-047 | Emergency guidance | Worker #2 | Deterministic emergency templates | In Active Development | Evidence not yet prepared | No LLM on emergency | 2026-07-28 |
| FEAT-048 | Doctor handoff report | Worker #2 | Structured report for doctor | In Active Development | Evidence not yet prepared | None | 2026-07-28 |

## AI Safety Runtime

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-050 | 13 safety detectors | Worker #2 | Every AI output checked | In Active Development | Evidence not yet prepared | Public-safe names only | 2026-07-28 |
| FEAT-051 | 6 safety decisions | Worker #2 | allow/rewrite/block/flag/emergency/degrade | In Active Development | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-052 | 3 operating modes | Worker #2 | standard/proactive/super_aktif | In Active Development | Evidence not yet prepared | Admin-controlled | 2026-07-28 |

## AI Infrastructure

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-055 | Vectorize memory | Worker #2 | Per-user AI memory | In Active Development | Evidence not yet prepared | Server-derived namespace | 2026-07-28 |
| FEAT-056 | Model routing fallback | Worker #2 | AI Gateway -> provider -> Workers AI -> deterministic | In Active Development | Evidence not yet prepared | Always has output | 2026-07-28 |
| FEAT-057 | AI Search knowledge base | Worker #2 | Education, first aid, FAQ search | In Active Development | Evidence not yet prepared | None | 2026-07-28 |

## Admin and Governance

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-060 | RBAC admin panel | Core Web App + Worker #1 | User/role/permission management | Private Beta | Evidence not yet prepared | Admin role required | 2026-07-28 |
| FEAT-061 | Billing (3 plans) | Core Web App + Worker #1 | Free, Premium, Family plans | Private Beta | Evidence not yet prepared | Third-party payment | 2026-07-28 |
| FEAT-062 | AI governance config | Core Web App + Worker #1 | AI model and safety config | Private Beta | Evidence not yet prepared | Admin-only | 2026-07-28 |
| FEAT-063 | Audit logging | Worker #1 | All admin mutations logged | Live | Evidence not yet prepared | None | 2026-07-28 |

## Authentication

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-065 | Email OTP auth | Core Web App + Worker #1 | Register/login with email OTP | Private Beta | Evidence not yet prepared | HTTP-only cookie | 2026-07-28 |
| FEAT-066 | Google OAuth | Core Web App + Worker #1 | Login with Google | Private Beta | Evidence not yet prepared | HTTP-only cookie | 2026-07-28 |
| FEAT-067 | Web push notifications | Core Web App + Worker #1 | Browser push notifications | Private Beta | Evidence not yet prepared | VAPID standard | 2026-07-28 |

## Accessibility and PWA

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-070 | 3 accessibility modes | Core Web App | normal, senior, high-contrast | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-071 | PWA install | Core Web App | Installable on mobile/desktop | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-072 | Offline shell | Core Web App | Basic functionality offline | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-073 | Bilingual (ID + EN) | Core Web App + Public Website | Indonesian and English | Private Beta | Evidence not yet prepared | None | 2026-07-28 |

## Content Engine

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-075 | Brand memory management | Content Engine Admin + Worker #5 | Brand positioning, tone, claims | In Active Development | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-076 | Content pillars and campaigns | Content Engine Admin + Worker #5 | Plan and manage content | In Active Development | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-077 | AI-assisted idea/draft generation | Content Engine Admin + Worker #5 | AI generates ideas and drafts | In Active Development | Evidence not yet prepared | Safety check before approval | 2026-07-28 |
| FEAT-078 | Approval workflow | Content Engine Admin + Worker #5 | Review and approve content | In Active Development | Evidence not yet prepared | Source reference verification | 2026-07-28 |

## Pattern Insights

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-080 | Sleep-BP pattern | Core Web App + Worker #1 | Correlate sleep with blood pressure | Planned | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-081 | Weight-BP pattern | Core Web App + Worker #1 | Correlate weight with blood pressure | Planned | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-082 | Medication adherence pattern | Core Web App + Worker #1 | Track medication adherence trends | Planned | Evidence not yet prepared | None | 2026-07-28 |

## Education

| ID | Capability | Component | User benefit | Status | Public evidence | Safety note | Last verified |
|---|---|---|---|---|---|---|---|
| FEAT-085 | Education cards | Core Web App + Worker #1 | Health education content | Private Beta | Evidence not yet prepared | None | 2026-07-28 |
| FEAT-086 | Knowledge base | Core Web App + Worker #1 | Searchable health articles | Private Beta | Evidence not yet prepared | None | 2026-07-28 |

---

> **Note**: Feature status is verified from READMEs, feature flags, and sprint documentation. Some statuses may need founder confirmation. No feature is marked Live unless it can be demonstrated in production.
