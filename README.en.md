# iSehat — AI-Assisted Family Health Companion

<p align="right">
  <a href="README.md">Bahasa Indonesia</a>
</p>

<p align="center">
  <img src="assets/brand/Logo.png" alt="iSehat Logo" width="180">
  &nbsp;&nbsp;
  <img src="assets/brand/ProfilePicture.png" alt="iSehat App Icon" width="96">
</p>

<p align="center">
  <strong>Family health data, finally organized.</strong><br>
  Record vitals, track trends, and generate doctor-ready reports — with AI-assisted input and deterministic medical guardrails.
</p>

<p align="center">
  <a href="https://isehat.biz.id"><img src="https://img.shields.io/badge/Website-isehat.biz.id-blue" alt="Website"></a>
  <a href="https://app.isehat.biz.id"><img src="https://img.shields.io/badge/Live%20App-app.isehat.biz.id-success" alt="Live App"></a>
  <img src="https://img.shields.io/badge/Status-Private%20Beta-orange" alt="Private Beta">
  <img src="https://img.shields.io/badge/Built%20on-Cloudflare-F38020" alt="Cloudflare">
</p>

<p align="center">
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/License-Custom-lightgrey" alt="License"></a>
  <a href="CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/Code%20of%20Conduct-View-blueviolet" alt="Code of Conduct"></a>
</p>

---

## Executive Summary

iSehat is a **family health management platform** that turns scattered home health measurements into structured, shareable records.

- **Problem**: Families track blood pressure, blood sugar, medication, and symptoms across notes, spreadsheets, and device apps — making it hard to spot trends or share accurate history with doctors.
- **Solution**: A single bilingual (ID/EN) PWA that records vitals, uses AI to read device photos, applies deterministic severity rules, and produces doctor-ready reports.
- **Go-to-market**: Freemium consumer app + caregiver/family linking + future B2B modules for clinics and insurers.
- **Tech**: Cloudflare-first (Workers, D1, R2, Queues, Pages), React SPA, Astro public site, WhatsApp/Telegram integrations.

---

## Live Product

| Resource | URL |
|---|---|
| 🌐 Public website | https://isehat.biz.id |
| 📱 Web application | https://app.isehat.biz.id |
| 🤖 Telegram bot | https://t.me/iSehatApp_bot |
| 📸 All screenshots | [Screenshot Manifest](docs/16_SCREENSHOT_MANIFEST.md) |

---

## Product in Action

These screenshots are captured directly from the live application using a demo account with fictitious data.

### Core Experience

<p align="center">
  <img src="assets/screenshots/app-screenshots/02-dashboard-today.png" width="30%" alt="Dashboard">
  <img src="assets/screenshots/app-screenshots/06-measurements-new.png" width="30%" alt="New Measurement">
  <img src="assets/screenshots/app-screenshots/12-symptoms.png" width="30%" alt="Symptom Log">
</p>

<p align="center">
  <em>Dashboard, New Measurement, and Symptom Log — the daily health workflow.</em>
</p>

### AI & Reports

<p align="center">
  <img src="assets/screenshots/app-screenshots/22-ai-clinical.png" width="30%" alt="AI Clinical Copilot">
  <img src="assets/screenshots/app-screenshots/11-report-doctor.png" width="30%" alt="Doctor Report">
  <img src="assets/screenshots/app-screenshots/25-caregiver.png" width="30%" alt="Caregiver Dashboard">
</p>

<p align="center">
  <em>AI Clinical Copilot, Doctor-Ready Report, and Caregiver Dashboard.</em>
</p>

### Public Website

<p align="center">
  <img src="assets/screenshots/site-landing-id.png" width="80%" alt="iSehat Landing Page">
</p>

<p align="center">
  <em>Landing page at <a href="https://isehat.biz.id">isehat.biz.id</a>.</em>
</p>

See the full screenshot catalog in [`docs/16_SCREENSHOT_MANIFEST.md`](docs/16_SCREENSHOT_MANIFEST.md).

---

## What iSehat Does

- **Daily health recording** — blood pressure, blood glucose, SpO2, temperature, weight, BMI, uric acid, cholesterol, and more.
- **AI-assisted device reading** — photograph a home health device; AI extracts values, but the user verifies before saving.
- **Rule-first interpretation** — deterministic severity rules from a medical rule engine always override AI narrative.
- **Trends & dashboards** — daily, weekly, and monthly views plus a Daily Health Hub.
- **Doctor-ready reports** — structured, PDF-ready reports for healthcare visits.
- **Family & caregiver linking** — share dashboards with explicit consent and emergency contacts.
- **Lifestyle trackers** — hydration, fasting, medication, and cycle tracking.
- **AI Clinical Copilot** — symptom checker and first-aid guidance with a 13-detector safety runtime.
- **Multi-channel access** — Telegram bot (live) and WhatsApp integration (in development).
- **Installable PWA** — works offline as an installed app.

---

## Why iSehat Wins

1. **Safety-first AI**: A deterministic medical rule engine blocks unsafe AI outputs. No diagnosis, no prescription changes.
2. **Family network effect**: Linking family members and caregivers increases stickiness and data completeness.
3. **Doctor-friendly output**: Reports are structured for clinical consumption, not just consumer dashboards.
4. **Edge-native platform**: Built on Cloudflare for global low-latency delivery at controlled cost.
5. **Bilingual from day one**: Native Indonesian and English support for Indonesia and regional expansion.

---

## Architecture at a Glance

iSehat is built as **nine independently deployed components** on a Cloudflare-first stack:

![iSehat Architecture](assets/diagrams/system-architecture.png)

See [System Architecture](docs/06_SYSTEM_ARCHITECTURE.md) and [Cloudflare Infrastructure](docs/11_CLOUDFLARE_INFRASTRUCTURE.md) for the deep dive.

---

## Medical Safety & Privacy Principles

iSehat is **not** a replacement for a doctor and does **not** provide diagnoses or prescriptions.

- **AI-assisted, not AI-diagnosis**: every AI-extracted value must be manually confirmed.
- **Rule-first**: deterministic severity rules take precedence over any AI output.
- **13-detector safety runtime**: every AI medical output is checked before being shown.
- **3 operating modes**: standard, proactive, and super-active (admin-controlled).
- **Consent-based sharing**: caregiver access requires explicit user consent.
- **Data minimisation**: only necessary data is collected and stored.

See [AI Safety Model](docs/10_AI_SAFETY.md) and [Security Model](docs/09_SECURITY_MODEL.md).

---

## Product Status & Roadmap

| Phase | Status |
|---|---|
| Core health logging (Sprint 1–4) | Live / Private Beta |
| Foundation, RBAC, billing (Sprint 5) | Private Beta |
| AI infrastructure, cycle, hydration (Sprint 5A–5E) | Private Beta |
| AI Clinical Copilot (Sprint 6) | In Active Development |
| WhatsApp AI companion (Sprint 6G) | In Active Development |
| Hardening + release gate (Sprint 6I) | Planned |

Full details: [Roadmap and Status](docs/14_ROADMAP_AND_STATUS.md).

---

## Documentation Map

| Document | Purpose |
|---|---|---|
| [Documentation Index](docs/00_DOCUMENTATION_INDEX.md) | Hub for all docs |
| [Product Vision](docs/01_PRODUCT_VISION.md) | Vision, mission, value proposition |
| [Public PRD](docs/02_PUBLIC_PRD.md) | Product requirements |
| [Public SRS](docs/03_PUBLIC_SRS.md) | Software requirements |
| [Feature Catalog](docs/05_FEATURE_CATALOG_AND_STATUS.md) | Capability status matrix |
| [System Architecture](docs/06_SYSTEM_ARCHITECTURE.md) | Architecture diagram |
| [Technology Stack](docs/07_TECHNOLOGY_STACK.md) | Tech stack per component |
| [AI Safety Model](docs/10_AI_SAFETY.md) | 13-detector safety runtime |
| [Cloudflare Infrastructure](docs/11_CLOUDFLARE_INFRASTRUCTURE.md) | 14+ services usage |
| [Test Strategy](docs/13_TEST_STRATEGY.md) | Test pyramid, 283 safety tests |
| [Roadmap and Status](docs/14_ROADMAP_AND_STATUS.md) | Release phases |
| [Screenshot Manifest](docs/16_SCREENSHOT_MANIFEST.md) | All product screenshots |
| [Reviewer Guide](docs/17_REVIEWER_GUIDE.md) | 5–10 minute quick-start |

---

## Component Summaries

- [Public Website](docs/components/site/README.md) — marketing, SEO, conversion (Astro SSG)
- [Core Web App](docs/components/web/README.md) — end-user React SPA + PWA
- [Content Engine](docs/components/content/README.md) — internal editorial/admin tool

Detailed source-code documentation (PRDs, API contracts, architecture) is kept in the private repository and can be shared with qualified reviewers under NDA.

---

## Founder & Business Contact

- **Business email**: ceo@isehat.biz.id
- **Website**: https://isehat.biz.id
- **Application**: https://app.isehat.biz.id
- **Instagram**: https://www.instagram.com/isehatapp/
- **Telegram bot**: https://t.me/iSehatApp_bot

---

## Public-Repository Limitations

This repository is a **documentation-only public repository**. It is not an open-source software repository.

- **No source code** — production source code for all nine components remains private.
- **No infrastructure configuration** — no worker configs, binding names, or internal IDs.
- **No database schema** — no table names, migrations, or SQL.
- **No API implementation** — no endpoint paths, request/response formats, or internal routes.
- **No secrets** — no API keys, tokens, or credentials.
- **No user data** — no personal health information.

See [Public/Private Boundary](docs/19_PUBLIC_PRIVATE_BOUNDARY.md) for the full list.

---

## License

This repository is licensed under a custom documentation notice. See [LICENSE.md](LICENSE.md) and [NOTICE.md](NOTICE.md) for details. The source code, brand, design, and implementation of iSehat remain proprietary and are not licensed for reproduction or use without written permission.
