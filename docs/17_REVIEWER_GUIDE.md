# Reviewer Guide

**Document purpose**: Provide a structured reading path for different types of reviewers.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-07-28
**Intended audience**: All reviewer types (accelerator, technical, security, medical, investor)
**Scope**: Recommended reading order by reviewer role, key questions to answer
**Out of scope**: Internal review processes, internal audit procedures
**Assumptions**: Reader is new to iSehat and needs a guided path
**Related documents**: [Documentation Index](00_DOCUMENTATION_INDEX.md), [Demo and Access Guide](15_DEMO_AND_ACCESS_GUIDE.md)

---

## 1. Quick Start (All Reviewers)

```text
5-minute overview:
  1. Read README.md (product summary, links, status badges)
  2. Read Product Vision (01_PRODUCT_VISION.md) — what is iSehat and why
  3. Read Feature Catalog (05_FEATURE_CATALOG_AND_STATUS.md) — what exists today
  4. Visit https://isehat.biz.id (public website)
  5. Visit https://app.isehat.biz.id (end-user app, if beta access available)
```

## 2. Reading Path by Reviewer Type

### Accelerator Program Reviewer

```text
Priority documents (read in order):
  1. README.md                          — Product overview
  2. 01_PRODUCT_VISION.md               — Vision, mission, value proposition
  3. 05_FEATURE_CATALOG_AND_STATUS.md   — What is built, what is in progress
  4. 14_ROADMAP_AND_STATUS.md           — Development phases, future plans
  5. 15_DEMO_AND_ACCESS_GUIDE.md        — How to try the product
  6. 02_PUBLIC_PRD.md                   — Product requirements (high level)

Key questions to answer:
  - Is the product vision clear and compelling?
  - Is the team building something that solves a real problem?
  - Is there evidence of traction (live product, active development)?
  - Is the AI safety approach credible for a health product?
  - Is the roadmap realistic?
```

### Technical / Architecture Reviewer

```text
Priority documents (read in order):
  1. 04_PRODUCT_SCOPE_AND_PROJECTS.md       — Nine-component overview
  2. 06_SYSTEM_ARCHITECTURE.md              — Topology, request flow, data boundaries
  3. 07_TECHNOLOGY_STACK.md                 — Tech stack per component
  4. 11_CLOUDFLARE_INFRASTRUCTURE.md        — Cloudflare services and strategy
  5. 08_DATA_FLOW.md                        — Data lifecycle, AI flow, boundaries
  6. 12_NON_FUNCTIONAL_REQUIREMENTS.md      — Performance, reliability, scalability
  7. 13_TEST_STRATEGY.md                    — Testing approach, safety suite
  8. ADR 0003 — Cloudflare-First Platform   — Architecture decision rationale

Key questions to answer:
  - Is the architecture sound and scalable?
  - Are data boundaries clearly enforced?
  - Is the edge-first approach appropriate?
  - Is the testing strategy comprehensive?
  - Are failure modes and resilience handled?
```

### Security Reviewer

```text
Priority documents (read in order):
  1. 09_SECURITY_MODEL.md                   — Auth, authz, data protection, secrets
  2. 08_DATA_FLOW.md                        — Data boundaries, sensitive data
  3. 10_AI_SAFETY.md                        — AI safety, cross-user leakage prevention
  4. 11_CLOUDFLARE_INFRASTRUCTURE.md        — Tunnel, D1 isolation, Vectorize
  5. 13_TEST_STRATEGY.md                    — Security testing (injection, IDOR, RBAC)
  6. ADR 0002 — Public/Private Boundary      — What is public vs private

Key questions to answer:
  - Is authentication properly implemented?
  - Is authorization deny-by-default?
  - Are secrets never in source or frontend?
  - Is cross-user data leakage prevented?
  - Are webhooks properly verified?
  - Is sensitive data consent-gated?
```

### Medical / Safety Reviewer

```text
Priority documents (read in order):
  1. 10_AI_SAFETY.md                        — 13 detectors, 3 operating modes, forbidden actions
  2. 08_DATA_FLOW.md §2 (AI Data Flow)      — Safety processing, emergency handling
  3. 09_SECURITY_MODEL.md §6 (Privacy)      — Consent model, sensitive data
  4. 13_TEST_STRATEGY.md §3 (Safety Suite)  — 283 safety tests, eval dataset
  5. 14_ROADMAP_AND_STATUS.md §1 (Sprint 6) — AI development phases
  6. ADR 0004 — AI-Assisted, Rule-First Safety — Safety decision rationale

Key questions to answer:
  - Does the AI ever give final diagnosis in standard mode? (No)
  - Does the AI ever prescribe medicine in standard/proactive mode? (No)
  - Is the medical disclaimer always present? (Yes, non-skippable)
  - Are emergencies handled without freeform AI text? (Yes, template only)
  - Is the deterministic rule engine the primary severity source? (Yes)
  - Can the AI downgrade emergency severity? (No, blocked)
  - Can the AI change user medication? (No, always blocked)
  - Is there a medical reviewer in the loop? (Yes, 200-output audit)
```

### Investor / Partnership Reviewer

```text
Priority documents (read in order):
  1. README.md                              — Product overview, status
  2. 01_PRODUCT_VISION.md                   — Market opportunity, value proposition
  3. 02_PUBLIC_PRD.md                       — Product scope, target users
  4. 05_FEATURE_CATALOG_AND_STATUS.md       — What is built, what is planned
  5. 14_ROADMAP_AND_STATUS.md               — Development timeline, future plans
  6. 12_NON_FUNCTIONAL_REQUIREMENTS.md      — Performance, scalability

Key questions to answer:
  - What is the market opportunity?
  - What is the current traction (live features, beta status)?
  - What is the monetization model (free + premium)?
  - What is the competitive advantage (AI safety, edge-first)?
  - What is the scalability path?
  - What are the key risks and mitigations?
```

## 3. Evidence Verification

### What to Verify

```text
Product is live:
  - Visit https://isehat.biz.id (should load)
  - Visit https://app.isehat.biz.id (should show login/register)
  - Check Instagram @isehatapp (should exist)
  - Check Telegram @iSehatApp_bot (should respond)

AI safety is real:
  - Try AI chat (if beta access)
  - Ask for a prescription → should be blocked
  - Ask about chest pain → should get emergency template
  - Check for medical disclaimer on every AI response

Architecture is as described:
  - Check response headers (Cloudflare)
  - Check page load speed (should be fast, edge-cached)
  - Check PWA installability (Add to Home Screen)
  - Check i18n (switch ID → EN)

Security is enforced:
  - Try accessing another user's data → should be denied
  - Check that no secrets are in the public repo (scan files)
  - Check that no internal identifiers appear in docs
```

## 4. Contact

```text
Questions about product:    ceo@isehat.biz.id
Beta access request:         ceo@isehat.biz.id
Security vulnerability:      See SECURITY.md
Partnership inquiry:          ceo@isehat.biz.id
```
