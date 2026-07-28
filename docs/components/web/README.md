# iSehat Core Web Application

> **URL**: https://app.isehat.biz.id  
> **Type**: React single-page application + installable PWA  
> **Hosting**: Cloudflare Pages with Pages Function API proxy

## Overview

The iSehat Core Web Application is the end-user product where users record daily health measurements, view trends, generate reports, and manage family or caregiver access.

## Core Capabilities

- Authentication and onboarding
- Recording of measurements: blood pressure, blood glucose, SpO2, temperature, weight, and more
- AI-assisted reading of device photos with manual verification
- Daily, weekly, and monthly dashboards
- Doctor-ready PDF reports
- Medication, fasting, hydration, and symptom tracking
- Family and caregiver linking with consent
- Telegram bot integration
- PWA installable with offline shell

## Tech Stack (High Level)

- React with TypeScript
- Vite build tool
- Custom i18n (Indonesian and English)
- Vanilla CSS with design tokens
- Service worker for PWA support

## Safety and Privacy

- Deterministic rule-first interpretation before any AI-assisted narrative
- User must verify AI-read values before saving
- No diagnosis, prescription, or medication dosing changes are provided
- Emergency red flags use deterministic guardrails
- Caregiver access requires explicit consent
- All sensitive health data is handled in the protected app environment

## Status

The application is in active development and private beta. Specific features may be Live, Beta, or Roadmap as documented on the public `/product` page.
