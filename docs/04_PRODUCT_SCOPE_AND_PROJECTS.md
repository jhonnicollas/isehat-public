# Product Scope and Projects

**Document purpose**: Describe the nine components of iSehat at a high level.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Technical reviewers, architecture reviewers
**Scope**: All nine components (3 frontend + 5 workers + 1 VPS)
**Out of scope**: Internal file trees, component names, route names, endpoint names, binding names
**Assumptions**: Reader understands basic cloud architecture concepts
**Related documents**: [System Architecture](06_SYSTEM_ARCHITECTURE.md), [Technology Stack](07_TECHNOLOGY_STACK.md)

---

## Overview

iSehat is built as a suite of nine independently deployed components. Each has its own audience, purpose, data boundary, and deployment lifecycle.

## Frontend Applications (3)

### Public Website

- **Audience**: Public visitors, potential users, reviewers
- **Purpose**: Marketing, blog, SEO, conversion to application registration
- **Tech**: Astro static site generator (SSG), Tailwind CSS, MDX blog
- **Data boundary**: No health data collected. Only contact form submissions (name, email, message).
- **Integration direction**: CTA links to the application registration page. No backend of its own.
- **Out of scope**: Health measurement recording, user authentication, admin functionality
- **Deployment**: Cloudflare Pages (static build)

### Core Web Application (End-User PWA)

- **Audience**: End users (health loggers, family managers, caregivers)
- **Purpose**: Main health-logging application — measurements, dashboards, reports, family, tracking, AI Clinical Copilot, admin
- **Tech**: React 19 SPA, Vite, TypeScript, vanilla CSS, custom SPA router, PWA (service worker + manifest)
- **Data boundary**: All health data is handled in this protected application environment. No health data on the public website.
- **Integration direction**: API calls proxied through Pages Functions to the API Gateway (Worker #1). AI Clinical Copilot requests proxied to the AI Orchestrator (Worker #2).
- **Out of scope**: Marketing content, blog, SEO, content engine admin
- **Deployment**: Cloudflare Pages (static build + Pages Function proxy)

### Content Engine Admin

- **Audience**: Internal editorial and marketing team
- **Purpose**: Content planning, AI-assisted idea and draft generation, safety review, approval workflow, audit logging
- **Tech**: React 19 SPA (tab-based), Vite, TypeScript, single CSS file, mock auth (development)
- **Data boundary**: Marketing content only. No health data. Separate D1 database (NOT shared with the main application database).
- **Integration direction**: API calls proxied through Pages Functions to the Content Engine Backend (Worker #5).
- **Out of scope**: Health measurement recording, end-user features, public website content management
- **Deployment**: Cloudflare Pages (static build + Pages Function proxy)

## Backend Workers (5 Cloudflare Workers)

### Worker #1 — Public API Gateway

- **Audience**: Core Web Application (via Pages Function proxy)
- **Purpose**: All public API endpoints — auth, measurements, AI Vision, dashboard, reports, cycle, hydration, symptoms, fasting, medications, family/caregiver, emergency, Telegram, WhatsApp linking, billing, admin, web push
- **Data boundary**: Shared D1 database with Workers #2, #3, #4. R2 for image storage.
- **Integration direction**: Proxies AI Clinical Copilot requests to Worker #2 via Service Binding. Produces messages to queues consumed by Worker #3.
- **Out of scope**: AI model routing, safety runtime execution, Vectorize operations, content engine backend
- **Deployment**: Cloudflare Workers

### Worker #2 — AI Clinical Copilot Orchestrator

- **Audience**: Worker #1 (via Service Binding only — no direct browser access)
- **Purpose**: AI clinical chat sessions, 13-detector safety runtime, model routing (AI Gateway -> third-party AI provider -> Workers AI -> deterministic fallback), Vectorize per-user memory, context package builder, first-aid engine, emergency guidance (deterministic, no LLM), doctor handoff reports, WhatsApp AI session management
- **Data boundary**: Shared D1 database. R2 for doctor handoff reports and eval results. Vectorize for per-user vector memory. KV for prompt/routing/config cache. AI Search for knowledge base.
- **Integration direction**: Called by Worker #1. Produces messages to queues consumed by Worker #3.
- **Out of scope**: Direct browser-facing endpoints, public API endpoints, content engine backend
- **Deployment**: Cloudflare Workers with Durable Objects (5 classes)

### Worker #3 — Jobs Worker

- **Audience**: Cloudflare Cron Triggers (automated) and queue producers (Workers #1 and #2)
- **Purpose**: Scheduled jobs (retention cleanup, reminders) and queue consumers (Telegram notifications, AI memory jobs, WhatsApp outbound, eval jobs)
- **Data boundary**: Shared D1 database. R2 for archives.
- **Integration direction**: Consumes queues from Workers #1 and #2. Calls Worker #1 internal endpoints for reminders. Forwards AI memory jobs to Worker #2.
- **Out of scope**: Public API endpoints, browser-facing endpoints, AI model routing
- **Deployment**: Cloudflare Workers (cron triggers + queue consumers)

### Worker #4 — Webhooks Worker

- **Audience**: External services (WhatsApp Baileys VPS, Telegram Bot API, Xendit billing)
- **Purpose**: External webhook gateway — signature validation, deduplication, rate limiting, forwarding to internal workers
- **Data boundary**: Shared D1 database. R2 for WhatsApp media storage.
- **Integration direction**: Receives webhooks from external services. Forwards to Workers #1 and #2 via Service Bindings.
- **Out of scope**: Business logic processing, AI model routing, public API endpoints
- **Deployment**: Cloudflare Workers

### Worker #5 — Content Engine Backend

- **Audience**: Content Engine Admin (via Pages Function proxy)
- **Purpose**: Brand memory, content pillars, campaigns, AI-assisted idea/draft generation, safety checks, approval queue, audit logging
- **Data boundary**: Separate D1 database (NOT shared with the main application database). No health data.
- **Integration direction**: Called by Content Engine Admin via Pages Functions.
- **Out of scope**: Health measurement recording, end-user features, AI Clinical Copilot
- **Deployment**: Cloudflare Workers

## VPS Engine (1)

### WhatsApp Baileys Engine

- **Audience**: WhatsApp users (via WhatsApp messaging)
- **Purpose**: WhatsApp message processing — receives messages, validates, forwards to Worker #4 webhook. Receives outbound messages from Worker #3, sends via Baileys.
- **Tech**: Node.js + PM2 (process manager), Baileys (WhatsApp library), Cloudflare Tunnel (VPS to edge connectivity)
- **Data boundary**: WhatsApp session state (Baileys auth). No D1, no R2. Health probe to Worker #4 every 5 minutes.
- **Integration direction**: Receives WhatsApp messages -> forwards to Worker #4. Receives outbound from Worker #3 -> sends via Baileys.
- **Out of scope**: Cloudflare Workers logic, D1 database access, R2 storage, AI model routing
- **Deployment**: VPS with PM2, connected via Cloudflare Tunnel

## Responsibility Boundaries Summary

| Component | Owns | Does NOT own |
|---|---|---|
| Public Website | Marketing content, blog, SEO | Health data, user auth, backend logic |
| Core Web App | UI, user interaction, PWA shell | Backend logic, database, AI models |
| Content Engine Admin | Marketing content workflow | Health data, end-user features |
| Worker #1 | Public API, auth, measurements | AI model routing, safety runtime |
| Worker #2 | AI orchestration, safety, Vectorize | Public API endpoints, browser access |
| Worker #3 | Cron, queues, retention | Public API, AI model routing |
| Worker #4 | Webhook validation, forwarding | Business logic, AI processing |
| Worker #5 | Content Engine backend | Health data, end-user features |
| WhatsApp Engine | WhatsApp session, message relay | D1, R2, AI logic, Cloudflare Workers |
