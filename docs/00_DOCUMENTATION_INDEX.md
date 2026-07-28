# Documentation Index

**Document purpose**: Navigation hub for all documentation in this repository.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Reviewers, partners, investors, accelerator programs
**Scope**: All public-facing documentation for the iSehat product
**Out of scope**: Private source code, infrastructure config, secrets, user data
**Assumptions**: Reader has no prior knowledge of iSehat
**Related documents**: README.md, all docs/*

---

## Product

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Product Vision](01_PRODUCT_VISION.md) | Vision, mission, value proposition | All | Active | 1.0 | 2026-07-28 | No |
| [Product Scope](04_PRODUCT_SCOPE_AND_PROJECTS.md) | Nine-component breakdown | Technical reviewers | Active | 1.0 | 2026-07-28 | No |
| [Feature Catalog](05_FEATURE_CATALOG_AND_STATUS.md) | Capability status matrix | All | Active | 1.0 | 2026-07-28 | Yes — feature status needs verification |

## Requirements

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Public PRD](02_PUBLIC_PRD.md) | Product requirements with IDs | Product reviewers | Active | 1.0 | 2026-07-28 | Yes — metrics and launch dates |
| [Public SRS](03_PUBLIC_SRS.md) | Software requirements with IDs | Technical reviewers | Active | 1.0 | 2026-07-28 | Yes — performance targets |
| [NFR](12_NON_FUNCTIONAL_REQUIREMENTS.md) | Non-functional requirements | Technical reviewers | Active | 1.0 | 2026-07-28 | Yes — quantitative targets |

## Architecture

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [System Architecture](06_SYSTEM_ARCHITECTURE.md) | High-level architecture diagram | Technical reviewers | Active | 1.0 | 2026-07-28 | No |
| [Technology Stack](07_TECHNOLOGY_STACK.md) | Tech stack per component | Technical reviewers | Active | 1.0 | 2026-07-28 | No |

## Security and Safety

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Data Flow](08_DATA_FLOW.md) | Data categories and privacy boundaries | Privacy reviewers | Active | 1.0 | 2026-07-28 | Yes — retention windows |
| [Security Model](09_SECURITY_MODEL.md) | Security objectives and threat model | Security reviewers | Active | 1.0 | 2026-07-28 | No |
| [AI Safety Model](10_AI_SAFETY.md) | 13 detectors, 3 modes, safety runtime | Medical/safety reviewers | Active | 1.0 | 2026-07-28 | Yes — medical reviewer audit |

## Platform and Operations

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Cloudflare Infrastructure](11_CLOUDFLARE_INFRASTRUCTURE.md) | 14+ services usage and growth plan | Cloudflare reviewers | Active | 1.0 | 2026-07-28 | Yes — credit usage plan |

## Quality and Release

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Test Strategy](13_TEST_STRATEGY.md) | Test pyramid, 283 safety tests | Technical reviewers | Active | 1.0 | 2026-07-28 | No |
| [Roadmap and Status](14_ROADMAP_AND_STATUS.md) | Release phases and conditions | All | Active | 1.0 | 2026-07-28 | Yes — release dates |

## Reviewer Evidence

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Demo and Access Guide](15_DEMO_AND_ACCESS_GUIDE.md) | Reviewer walkthrough | Reviewers | Active | 1.0 | 2026-07-28 | Yes — demo credentials |
| [Screenshot Manifest](16_SCREENSHOT_MANIFEST.md) | Screenshot checklist | Reviewers | Active | 1.0 | 2026-07-28 | Yes — screenshot availability |
| [Reviewer Guide](17_REVIEWER_GUIDE.md) | 5-10 minute quick-start | Reviewers | Active | 1.0 | 2026-07-28 | No |

## Governance

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Glossary](18_GLOSSARY.md) | Term definitions | All | Active | 1.0 | 2026-07-28 | No |
| [Public/Private Boundary](19_PUBLIC_PRIVATE_BOUNDARY.md) | Included vs excluded | All | Active | 1.0 | 2026-07-28 | No |
| [Audit and Compliance](20_AUDIT_AND_COMPLIANCE.md) | Audit results | All | Active | 1.0 | 2026-07-28 | No |

## Component Summaries

High-level overviews of each product surface.

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [Public Website](../docs/components/site/README.md) | Marketing site overview | All | Active | 1.0 | 2026-07-29 | No |
| [Core Web App](../docs/components/web/README.md) | End-user React SPA + PWA | All | Active | 1.0 | 2026-07-29 | No |
| [Content Engine](../docs/components/content/README.md) | Internal content admin tool | Internal team | Active | 1.0 | 2026-07-29 | No |

## Source-Code Documentation

Detailed source-code documentation (PRDs, API contracts, and architecture notes) is kept in the private repository and is not published in this public documentation repo. Access can be granted to qualified reviewers under NDA.

## ADRs

| Document | Purpose | Audience | Status | Version | Last verified | Founder confirmation? |
|---|---|---|---|---|---|---|
| [ADR 0001](adr/0001-documentation-only-repository.md) | Documentation-only repo decision | Technical reviewers | Accepted | 1.0 | 2026-07-28 | No |
| [ADR 0002](adr/0002-public-private-boundary.md) | Public/private boundary decision | Technical reviewers | Accepted | 1.0 | 2026-07-28 | No |
| [ADR 0003](adr/0003-cloudflare-first-platform.md) | Cloudflare-first platform decision | Technical reviewers | Accepted | 1.0 | 2026-07-28 | No |
| [ADR 0004](adr/0004-ai-assisted-rule-first-safety.md) | AI-assisted rule-first safety decision | Medical/safety reviewers | Accepted | 1.0 | 2026-07-28 | Yes — medical reviewer sign-off |
