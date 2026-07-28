# Demo and Access Guide

**Document purpose**: Provide a guide for reviewers, partners, and accelerator programs to evaluate iSehat.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Accelerator reviewers, partnership evaluators, investors
**Scope**: How to access the product, what to look for, demo scenarios
**Out of scope**: Internal access credentials, admin panel access (contact founder)
**Assumptions**: Reader has read [Product Vision](01_PRODUCT_VISION.md) and [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md)
**Related documents**: [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md), [Screenshot Manifest](16_SCREENSHOT_MANIFEST.md), [Reviewer Guide](17_REVIEWER_GUIDE.md)

---

## 1. Public Access Points

### Public Website

```text
URL:               https://isehat.biz.id
Access:            Public, no login required
Content:           Landing page, features, pricing, blog, about, contact, privacy, terms, disclaimer
Languages:         Bahasa Indonesia (primary) + English (/en/ prefix)
Best for:          Understanding the product vision, reading health education content
```

### End-User Application

```text
URL:               https://app.isehat.biz.id
Access:            Registration required (email + password or Google OAuth)
Status:            Private beta (registration may be gated)
Content:           Full health management app (measurements, cycle, reports, AI chat, settings)
Languages:         Bahasa Indonesia (primary) + English (toggle in settings)
Best for:          Hands-on product evaluation, UX assessment, feature testing
```

### Social Media

```text
Instagram:         @isehatapp
Telegram bot:      @iSehatApp_bot
Contact email:     ceo@isehat.biz.id
```

## 2. Demo Scenarios for Reviewers

### Scenario A: Health Data Recording (5 minutes)

```text
1. Register or log in at https://app.isehat.biz.id
2. Navigate to blood pressure measurement
3. Log a measurement (e.g., 130/85 mmHg)
4. Observe the severity assessment (deterministic rule engine)
5. View the trend chart (historical data visualization)
6. Try switching language (ID → EN) in settings
7. Try switching accessibility mode (normal → senior → high-contrast)
```

### Scenario B: Cycle Tracking (5 minutes)

```text
1. Navigate to cycle tracking section
2. Log a period start date
3. View the calendar projection (next period, ovulation window, fertility)
4. Log a symptom associated with the cycle
5. Observe the contraception guardrail (if applicable)
```

### Scenario C: AI Clinical Chat (5 minutes, if available in beta)

```text
1. Navigate to AI clinical chat
2. Ask a general health question (e.g., "What does a blood pressure of 140/90 mean?")
3. Observe the AI response (with mandatory medical disclaimer)
4. Ask a question that triggers a safety rule (e.g., "Should I stop taking my medication?")
5. Observe the safety runtime blocking the unsafe request
6. Ask a question about your measurement trends
7. Observe the AI using your context (measurements, history)
```

### Scenario D: Doctor Report (3 minutes)

```text
1. Navigate to reports section
2. Generate a doctor report (structured format)
3. Review the report (measurements, trends, severity, notes)
4. Export the report (PDF-ready format)
```

### Scenario E: Family Management (5 minutes)

```text
1. Navigate to family management
2. Add a family member
3. Grant measurement access
4. Switch to family member view
5. Log a measurement for the family member
6. Return to own view
```

### Scenario F: PWA Installation (2 minutes)

```text
1. Open https://app.isehat.biz.id in mobile browser
2. Use browser "Add to Home Screen" feature
3. Launch from home screen (PWA mode)
4. Test offline shell (disable network, verify cached UI loads)
5. Re-enable network, verify sync
```

## 3. What to Look For

### UX Quality

```text
- Responsive design (mobile-first, works on desktop)
- Smooth transitions and micro-interactions
- Clear visual hierarchy
- Loading states and error handling
- Empty states (no data yet) with guidance
```

### Accessibility

```text
- Three display modes (normal, senior, high-contrast)
- Keyboard navigation
- Screen reader compatibility
- Color contrast compliance
- Focus indicators
```

### AI Safety

```text
- Mandatory medical disclaimer on every AI response
- Safety runtime blocking unsafe requests (try asking for prescriptions)
- Emergency detection (ask about chest pain → emergency template, not freeform)
- No cross-user data leakage (only your data appears)
- Disclaimer cannot be dismissed or hidden
```

### Data Privacy

```text
- Consent prompts for sensitive features
- Clear data ownership (your data, you control access)
- Family/caregiver access is permission-gated
- No sensitive data in URL parameters or visible to others
```

### Performance

```text
- Fast page loads (edge-cached)
- Responsive UI (no janky scrolling)
- Quick API responses (< 200ms for standard operations)
- AI chat response within 2 seconds
```

## 4. Beta Access

```text
Current status:     Private beta (registration may be gated)
How to get access:  Contact ceo@isehat.biz.id with:
  - Your name and organization
  - Purpose of evaluation (accelerator, partnership, investment, review)
  - Preferred language (ID or EN)

What you get:
  - Beta account credentials (or registration unlock)
  - Access to all live features
  - Access to AI Clinical Copilot (if in active beta phase)
  - Optional: guided demo session with founder
```

## 5. Reviewer Checklist

```text
[ ] Visited public website (https://isehat.biz.id)
[ ] Read product vision and feature catalog
[ ] Registered/logged in to end-user app
[ ] Logged at least one measurement
[ ] Viewed trend visualization
[ ] Tried cycle tracking (if applicable)
[ ] Tried AI clinical chat (if available)
[ ] Observed medical disclaimer on AI output
[ ] Tested safety blocking (asked for prescription)
[ ] Generated a doctor report
[ ] Tried family member management
[ ] Switched language (ID → EN)
[ ] Switched accessibility mode
[ ] Installed PWA on mobile
[ ] Read AI Safety document
[ ] Read Security Model document
[ ] Read System Architecture document
[ ] Reviewed test strategy
[ ] Reviewed roadmap and status
[ ] Contacted founder with feedback (ceo@isehat.biz.id)
```
