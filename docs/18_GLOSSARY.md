# Glossary

**Document purpose**: Define terms and acronyms used throughout the iSehat documentation.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-07-28
**Intended audience**: All readers
**Scope**: Product, technical, medical, and infrastructure terms
**Out of scope**: Internal code names, internal project codenames
**Assumptions**: None
**Related documents**: All docs/*

---

## Product Terms

| Term | Definition |
|---|---|
| iSehat | Family health management platform for recording health data, monitoring trends, and AI-assisted health guidance. |
| End-User App | The main web application for users (React SPA + PWA). |
| Public Website | The marketing/content website (Astro SSG). |
| Content Engine | The internal editorial admin UI for managing blog content. |
| AI Clinical Copilot | The AI-powered health chat assistant with 13-detector safety runtime. |
| Doctor Report | A structured health summary that users can generate for doctor visits. |
| Deterministic Metric Rules | Server-side rules that determine measurement severity and status without AI. |
| Operating Mode | The AI behavior mode (standard, proactive, super_aktif) set by Super Admin. |

## Technical Terms

| Term | Definition |
|---|---|
| Cloudflare Pages | Static site hosting with edge caching and Pages Functions support. |
| Cloudflare Workers | Serverless edge compute platform (runs code at nearest data center). |
| Pages Function | A serverless function deployed alongside Pages for API proxying. |
| Service Binding | A Cloudflare feature for one Worker to call another Worker directly (encrypted, no public network). |
| D1 | Cloudflare's edge SQLite database with read replicas. |
| R2 | Cloudflare's S3-compatible object storage with no egress fees. |
| Vectorize | Cloudflare's vector database for AI embeddings and similarity search. |
| AI Search | Cloudflare's semantic search service (hybrid vector + keyword). |
| Workers AI | Cloudflare's built-in AI models running at the edge. |
| AI Gateway | Cloudflare's AI model routing, caching, and rate-limiting service. |
| KV | Cloudflare Key-Value store (eventually consistent, edge-cached). |
| Durable Objects | Cloudflare's stateful edge compute (single-instance consistency). |
| Queues | Cloudflare's async message queue service. |
| Cron Triggers | Cloudflare's scheduled job execution for Workers. |
| Cloudflare Tunnel | Secure tunnel from a server to Cloudflare edge (no public IP needed). |
| SPA | Single Page Application (client-side rendered web app). |
| SSG | Static Site Generation (pre-rendered HTML at build time). |
| PWA | Progressive Web App (installable, offline-capable web app). |
| VAPID | Voluntary Application Server Identification (web push standard). |
| RBAC | Role-Based Access Control. |
| IDOR | Insecure Direct Object Reference (a vulnerability type). |
| HMAC | Hash-based Message Authentication Code. |
| OAuth 2.0 | Open authorization standard for third-party sign-in. |
| OTP | One-Time Password (time-limited verification code). |

## AI Safety Terms

| Term | Definition |
|---|---|
| Safety Runtime | The system that processes every AI output through 13 detectors before returning to user. |
| Safety Detector | A specialized check that detects a specific type of AI safety violation. |
| Safety Decision | The outcome of the safety runtime: ALLOW, REWRITE, BLOCK, FLAG, EMERGENCY, or DEGRADE. |
| Red Flag | A symptom or measurement that indicates a potential medical emergency. |
| Emergency Template | A pre-written, non-AI-generated response for emergency situations (no LLM freeform). |
| Deterministic Pre-check | A rule-based check that runs BEFORE any LLM call to detect emergencies. |
| Medical Disclaimer | A mandatory, non-skippable text affirming AI is not a replacement for professional care. |
| Answer Type | The category of AI response (11 allowed, 5 forbidden depending on mode). |
| Prompt Injection | An attack where malicious instructions are embedded in user input to manipulate AI. |
| Vectorize Namespace | A per-user isolation boundary for AI memory (user:{userId}, server-derived). |
| Evaluation Dataset | A set of 1000 test cases used to measure AI output quality before release. |
| Release Gate | A 16-step validation process that must pass before AI is enabled for premium users. |

## Infrastructure Terms

| Term | Definition |
|---|---|
| Edge | Cloudflare's global network of data centers in 330+ cities. |
| Edge-First | Architecture where requests are handled at the nearest edge location, not a central server. |
| Baileys | An open-source WhatsApp Web API library used on the VPS. |
| PM2 | A Node.js process manager used on the VPS for the WhatsApp Engine. |
| Xendit | An Indonesian payment gateway provider. |
| Wrangler | Cloudflare's CLI tool for deploying and managing Workers. |

## Medical Terms (as used in iSehat context)

| Term | Definition |
|---|---|
| Blood Pressure (BP) | Measurement of pressure in arteries (systolic/diastolic, mmHg). |
| Blood Sugar (BS) | Blood glucose level (mg/dL). |
| Cycle Tracking | Menstrual cycle monitoring (period, ovulation, fertility window). |
| Overhydration Guard | A safety rule that triggers a safety event when water intake exceeds 5000ml. |
| Contraception Guardrail | A blocking UI enforcement for cycle-related medication interactions. |
| Severity | The level of concern for a measurement (normal, elevated, high, critical). |
| Symptom Log | A user-recorded log of physical symptoms with optional severity. |
