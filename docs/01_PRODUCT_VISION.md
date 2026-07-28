# Product Vision

**Document purpose**: Define the product vision, mission, and long-term direction of iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Reviewers, partners, investors, accelerator programs
**Scope**: Product vision, mission, value proposition, principles, differentiation
**Out of scope**: Technical implementation, specific feature specs, release dates
**Assumptions**: Reader understands the general HealthTech landscape in Indonesia
**Related documents**: README.md, [Public PRD](02_PUBLIC_PRD.md), [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md)

---

## Vision

Every family in Indonesia should be able to record, understand, and act on their daily health data — without needing expensive devices, complex apps, or constant doctor visits. iSehat envisions a future where a smartphone is enough to build a structured, doctor-ready health record for the entire family.

## Mission

Make daily health logging effortless, accurate, and shareable. Help families turn scattered measurements into structured trends and reports that make doctor visits more productive. Do this with a rule-first, AI-assisted approach that keeps humans in control and never replaces professional medical care.

## Problem Statement

Millions of Indonesian families manage chronic conditions (hypertension, diabetes) using home devices (blood pressure monitors, glucometers, oximeters). But the data is:

- **Unrecorded** — measurements are taken but never logged
- **Fragmented** — each family member's data is in a different notebook or memory
- **Unstructured** — no trends, no analysis, no context for doctors
- **Inaccessible** — caregivers and family members cannot see each other's data
- **Lost** — when visiting a doctor, patients cannot recall specific values or trends

## Target Users

1. **Family health manager** — typically a parent or adult child who records their own and their family's measurements
2. **Chronic condition patient** — someone who needs to log blood pressure, blood glucose, or other vitals regularly
3. **Caregiver** — a family member who monitors an elderly parent's health remotely
4. **Doctor-visit preparer** — someone who wants to bring structured data to a consultation

## Jobs-to-be-Done

1. Record a health measurement quickly and accurately
2. See trends over time (daily, weekly, monthly)
3. Generate a report that a doctor can read in 2 minutes
4. Share health status with a family member or caregiver
5. Get a reminder to take a measurement or medication
6. Understand whether a reading is normal, elevated, or critical (without self-diagnosing)
7. Log a symptom and know if it warrants urgent attention
8. Get AI-assisted help understanding patterns and preparing for a doctor visit

## Value Proposition

| For | Who want to | iSehat helps by | Unlike |
|---|---|---|---|
| Families | Track health data without complex tools | Providing a simple PWA that reads device photos with AI | Paper notebooks or generic note apps |
| Chronic patients | Prepare for doctor visits | Generating structured, doctor-ready reports | Forgetting values or bringing unorganized data |
| Caregivers | Monitor family remotely | Linking with consent and sharing dashboards | Phone calls asking "how's your blood pressure?" |
| Doctors | Get structured patient data | Receiving a clear report with trends and context | Patient memory and scattered notes |

## Product Principles

1. **Rule-first, AI-assisted** — deterministic medical rules always take precedence over AI output
2. **Human in control** — every AI-extracted value must be manually verified before saving
3. **Not a doctor** — iSehat never diagnoses, prescribes, or replaces professional care
4. **Privacy by design** — sensitive health data is gated by consent and encrypted
5. **Bilingual first** — Indonesian and English from day one
6. **Accessible** — senior mode and high-contrast mode for elderly users
7. **Offline-capable** — PWA with offline shell for unreliable connectivity

## Differentiation

- **AI Vision for device reading** — photograph a device, AI extracts values, user verifies
- **13-detector safety runtime** — every AI medical output passes through 13 safety checks
- **3 operating modes** — standard, proactive, super_aktif (admin-controlled AI boundary)
- **WhatsApp AI companion** — health logging and guidance via WhatsApp
- **Cloudflare-edge architecture** — 9 components, 14+ Cloudflare services, edge-first
- **Family-first** — caregiver linking, consent-based access, emergency contacts

## Current Lifecycle Stage

iSehat is in **Private Beta** with active development. Core health logging is operational. AI Clinical Copilot and WhatsApp integration are in active development. The product is being used by a limited set of testers.

## Long-term Direction

- Expand AI Clinical Copilot capabilities (with medical reviewer governance)
- Deepen WhatsApp integration for rural/low-literacy users
- Add more device types and metrics
- Build pattern detection across multiple metrics (sleep-BP, weight-BP, medication adherence)
- Expand to more Southeast Asian markets

## Non-Medical Positioning

iSehat is a **health data management and preparation tool**, not a medical device, diagnostic tool, or telemedicine platform. It helps users record, organise, and share their health data. It does not replace a doctor, does not diagnose, and does not prescribe.

## Outcome Categories

We measure success qualitatively in the following categories (quantitative metrics are not publicly disclosed at this stage):

- **Data capture rate** — are users logging measurements regularly?
- **Report utilisation** — are users generating and bringing doctor-ready reports to visits?
- **Family engagement** — are caregivers and family members actively linked?
- **Safety events** — are red flags being detected and escalated correctly?
- **AI accuracy** — are AI-extracted values matching manual verification?

> **Founder confirmation required**: All quantitative metrics (user count, MAU, retention rate) are not publicly disclosed.
