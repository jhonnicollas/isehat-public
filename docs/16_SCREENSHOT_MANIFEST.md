# Screenshot Manifest

**Document purpose**: Catalog all screenshots and visual evidence of the iSehat product.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-07-28
**Intended audience**: Reviewers, partners, accelerator programs
**Scope**: Planned screenshots for the public repository, their location, and description
**Out of scope**: Internal UI states, admin-only screens (unless explicitly approved)
**Assumptions**: Screenshots will be captured from the live product
**Related documents**: [Demo and Access Guide](15_DEMO_AND_ACCESS_GUIDE.md), [Reviewer Guide](17_REVIEWER_GUIDE.md)

---

## 1. Screenshot Categories

Screenshots are organized into three categories:

```text
brand/      — Logo, app icon, brand colors
diagrams/   — Architecture diagrams, flow diagrams, data boundary maps
screenshots/ — Product UI screenshots (user-facing surfaces only)
```

## 2. Brand Assets

| # | Asset | File | Status | Description |
|---|---|---|---|---|
| 1 | iSehat logo | assets/brand/Logo.png | ✅ Captured | Primary logo (512×512) |
| 2 | iSehat profile picture | assets/brand/ProfilePicture.png | ✅ Captured | Profile/app icon image (512×512) |
| 3 | iSehat logo (light) | assets/brand/logo-light.png | 📋 Planned | Primary logo on light background |
| 4 | iSehat logo (dark) | assets/brand/logo-dark.png | 📋 Planned | Primary logo on dark background |
| 5 | App icon | assets/brand/app-icon.png | 📋 Planned | PWA app icon (512×512) |
| 6 | Favicon | assets/brand/favicon.ico | 📋 Planned | Browser favicon |
| 7 | OG image | assets/brand/og-image.png | 📋 Planned | Open Graph social share image |

## 3. Architecture Diagrams

| # | Diagram | File | Status | Description |
|---|---|---|---|---|
| 1 | System architecture | assets/diagrams/system-architecture.png | ✅ Captured | Nine-component topology diagram |
| 2 | Request flow | assets/diagrams/request-flow.png | ✅ Captured | Standard + AI + WhatsApp request flows |
| 3 | Data boundary map | assets/diagrams/data-boundaries.png | ✅ Captured | Cross-component data access boundaries |
| 4 | AI safety pipeline | assets/diagrams/ai-safety-pipeline.png | ✅ Captured | Pre-LLM checks + 13-detector post-LLM pipeline |
| 5 | Model routing | assets/diagrams/model-routing.png | ✅ Captured | AI Gateway fallback chain (3-tier) |
| 6 | WhatsApp flow | assets/diagrams/whatsapp-flow.png | ✅ Captured | Inbound + outbound WhatsApp message flow |

## 4. Product Screenshots

### Public Website

| # | Screen | File | Status | Description |
|---|---|---|---|---|
| 1 | Landing page (ID) | assets/screenshots/site-landing-id.png | ✅ Captured | isehat.biz.id landing page |
| 2 | Landing page (EN) | assets/screenshots/site-landing-en.png | ✅ Captured | /en/ landing page |
| 3 | Features page (ID) | assets/screenshots/site-features.png | ✅ Captured | Features overview (ID) |
| 3b | Features page (EN) | assets/screenshots/site-features-en.png | ✅ Captured | Features overview (EN) |
| 4 | Pricing page (ID) | assets/screenshots/site-pricing.png | ✅ Captured | Plan comparison (ID) |
| 4b | Pricing page (EN) | assets/screenshots/site-pricing-en.png | ✅ Captured | Plan comparison (EN) |
| 5 | Blog page | assets/screenshots/site-blog.png | ✅ Captured | Blog listing |
| 5b | About page | assets/screenshots/site-about.png | ✅ Captured | About / company info |
| 5c | Contact page | assets/screenshots/site-contact.png | ✅ Captured | Contact form |
| 5d | Product page | assets/screenshots/site-product.png | ✅ Captured | Product status / architecture evidence |
| 5e | Disclaimer page | assets/screenshots/site-disclaimer.png | ✅ Captured | Medical disclaimer page |
| 5f | Privacy page | assets/screenshots/site-privacy.png | ✅ Captured | Privacy policy page |
| 5g | Terms page | assets/screenshots/site-terms.png | ✅ Captured | Terms of service page |
| 6 | Blog article | assets/screenshots/site-blog-article.png | 📋 Planned | Blog article detail (needs specific slug) |

### End-User App

Captured from the live application using the demo account (`demo@isehat.biz.id`). Screenshots were taken at 1920×1080 desktop resolution and are stored in `assets/screenshots/app-screenshots/`.

| # | Screen | File | Status | Description |
|---|---|---|---|---|
| 7 | Login page | assets/screenshots/app-screenshots/01-login.png | ✅ Captured | Login form with email + Google OAuth options. |
| 8 | Dashboard — Today | assets/screenshots/app-screenshots/02-dashboard-today.png | ✅ Captured | Daily health summary and control center. |
| 9 | Dashboard — Weekly View | assets/screenshots/app-screenshots/03-dashboard-weekly.png | ✅ Captured | Weekly dashboard view (currently resolves to the main dashboard). |
| 10 | Dashboard — Monthly Summary | assets/screenshots/app-screenshots/04-dashboard-monthly.png | ✅ Captured | Monthly dashboard view (currently resolves to the main dashboard). |
| 11 | Daily Health Hub | assets/screenshots/app-screenshots/05-daily-health-hub.png | ✅ Captured | Daily health hub (currently resolves to the main dashboard). |
| 12 | New Measurement | assets/screenshots/app-screenshots/06-measurements-new.png | ✅ Captured | Measurement selection and entry form. |
| 13 | Measurement History | assets/screenshots/app-screenshots/07-measurements-history.png | ✅ Captured | Historical measurement records and timeline. |
| 14 | Daily Report | assets/screenshots/app-screenshots/08-report-daily.png | ✅ Captured | Daily health report summary. |
| 15 | Weekly Report | assets/screenshots/app-screenshots/09-report-weekly.png | ✅ Captured | Weekly aggregated health report. |
| 16 | Monthly Report | assets/screenshots/app-screenshots/10-report-monthly.png | ✅ Captured | Monthly aggregated health report. |
| 17 | Doctor Report | assets/screenshots/app-screenshots/11-report-doctor.png | ✅ Captured | PDF-ready report for healthcare providers. |
| 18 | Symptom Log | assets/screenshots/app-screenshots/12-symptoms.png | ✅ Captured | Daily symptom logging (body area, VAS, mood). |
| 19 | Hydration Tracker | assets/screenshots/app-screenshots/13-hydration.png | ✅ Captured | Daily hydration intake tracker. |
| 20 | Hydration History | assets/screenshots/app-screenshots/14-hydration-history.png | ✅ Captured | Historical water intake logs. |
| 21 | Hydration Settings | assets/screenshots/app-screenshots/15-hydration-settings.png | ✅ Captured | Hydration reminder settings and targets. |
| 22 | Cycle Tracking | assets/screenshots/app-screenshots/16-cycle.png | ✅ Captured | Period tracking calendar and phase indicators. |
| 23 | Fasting | assets/screenshots/app-screenshots/17-fasting.png | ✅ Captured | Fasting timer and session tracking. |
| 24 | Medications | assets/screenshots/app-screenshots/18-medications.png | ✅ Captured | Medication log and schedule management. |
| 25 | Patterns | assets/screenshots/app-screenshots/19-patterns.png | ✅ Captured | Health pattern detection and insights. |
| 26 | Reminders | assets/screenshots/app-screenshots/20-reminders.png | ✅ Captured | Measurement and hydration reminders. |
| 27 | AI Assistant | assets/screenshots/app-screenshots/21-ai-assistant.png | ✅ Captured | General AI assistant chat interface. |
| 28 | AI Clinical Copilot | assets/screenshots/app-screenshots/22-ai-clinical.png | ✅ Captured | Clinical copilot for symptom and first-aid guidance. |
| 29 | AI Memory | assets/screenshots/app-screenshots/23-ai-memory.png | ✅ Captured | AI memory and context management. |
| 30 | Family & Caregiver | assets/screenshots/app-screenshots/24-family.png | ✅ Captured | Family member linking and caregiver invitations. |
| 31 | Caregiver Dashboard | assets/screenshots/app-screenshots/25-caregiver.png | ✅ Captured | Caregiver overview for linked dependents. |
| 32 | Emergency Contacts | assets/screenshots/app-screenshots/26-emergency.png | ✅ Captured | Emergency contact management (currently resolves to the main dashboard). |
| 33 | Alerts | assets/screenshots/app-screenshots/27-alerts.png | ✅ Captured | Notifications and health alerts list. |
| 34 | Education | assets/screenshots/app-screenshots/28-education.png | ✅ Captured | Education content hub (currently resolves to the main dashboard). |
| 35 | Help Center | assets/screenshots/app-screenshots/29-help.png | ✅ Captured | Help center with search and articles (currently resolves to the main dashboard). |
| 36 | Profile Settings | assets/screenshots/app-screenshots/30-settings-profile.png | ✅ Captured | User profile and account settings. |
| 37 | App Settings | assets/screenshots/app-screenshots/31-settings-app.png | ✅ Captured | Theme, language, and accessibility settings. |
| 38 | Billing Settings | assets/screenshots/app-screenshots/32-settings-billing.png | ✅ Captured | Subscription and billing management. |
| 39 | Telegram Settings | assets/screenshots/app-screenshots/33-settings-telegram.png | ✅ Captured | Telegram bot linking (currently resolves to the main dashboard). |
| 40 | Admin Panel | assets/screenshots/app-screenshots/34-admin.png | ✅ Captured | Admin dashboard for RBAC, billing, AI governance. |


### Content Engine

| # | Screen | File | Status | Description |
|---|---|---|---|---|
| 25 | Content Engine login | assets/screenshots/content-login.png | 📋 Planned | Requires admin access |
| 26 | Article editor | assets/screenshots/content-editor.png | 📋 Planned | Requires admin access |
| 27 | Article list | assets/screenshots/content-list.png | 📋 Planned | Requires admin access |

## 5. Screenshot Guidelines

```text
Resolution:     1920×1080 (desktop), 390×844 (mobile iPhone 12)
Format:         PNG (lossless)
File size:      < 500KB per screenshot (optimize with pngcrush or similar)
Naming:         lowercase-hyphenated, component-prefix (site-, app-, content-)
Language:       Both ID and EN where applicable (screenshot both if UI changes)
Sensitive data: All screenshots use DEMO ACCOUNT with fake data only
                   No real user data in any screenshot
                   No real names, emails, or phone numbers
Watermark:      No watermark (screenshots are product evidence)
Alt text:       Every screenshot referenced in docs must have alt text
```

## 6. Capture Status

```text
Captured:          47 screenshots from live product
                    - 13 public website pages
                    - 34 authenticated end-user app screens (login + dashboard + 32 menu routes)
Remaining:          3 screenshots require admin access (Content Engine)
                    1 blog article screenshot (needs specific article slug)
                    5 brand assets + 6 diagrams to be created
Priority:           P0 = landing ✅, login ✅, dashboard ✅, all major app routes ✅
                    P1 = distinct weekly/monthly dashboard views, emergency contacts, education, help, telegram settings
                    P2 = accessibility modes, PWA install prompt, content engine, brand assets, diagrams

Note: A small number of captured routes (weekly/monthly dashboard, daily health hub, emergency
contacts, education, help, telegram settings) currently resolve to the main dashboard view in the
live app. Their screenshots are included for completeness and will be re-captured once the
dedicated UIs for those routes are enabled.
```
