# ADR 0002 — Public/Private Boundary

**Date**: 2026-07-28
**Status**: Accepted
**Decision makers**: iSehat founder

---

## Context

With the decision to maintain a documentation-only public repository (ADR 0001), a clear boundary must be defined between what is public-safe to document and what must remain strictly private. This boundary must be enforceable, verifiable, and consistent across all nine components.

The product uses internal identifiers (worker names, subdomains, D1 UUIDs, binding names, table names, endpoint paths) that are essential for development but would pose security risks if exposed publicly.

## Decision

A strict public/private boundary is defined as follows:

**Public (in this repo):**
- Product vision, PRD, SRS (high-level, no implementation detail)
- Architecture topology (component roles, request flow, data boundaries — using generic labels)
- Technology stack (public framework names, not internal config)
- Security model (approach and principles, not exact parameters)
- AI safety model (detector names, modes, forbidden actions — not implementation)
- Test strategy (test types and counts, not test code)
- Roadmap, demo guide, screenshots, reviewer guide, glossary
- Governance files, ADRs, asset manifests, GitHub templates

**Private (NOT in this repo):**
- All source code (.ts, .tsx, .js, .jsx, .astro, .css, .mjs)
- All configuration files (wrangler.toml, vite.config.ts, astro.config.mjs, tsconfig.json)
- All package manifests (package.json, package-lock.json)
- All migration SQL files
- All test files
- All secrets, API keys, credentials, tokens
- All internal identifiers (worker names, subdomains, D1 UUIDs, binding names, table names, endpoint paths, feature codes, config keys, permission codes, prompt codes)
- All user data
- All internal documentation (detailed PRDs, API contracts, schema SQL, safety specs, etc.)

## Rationale

1. **Security by obscurity is not the strategy, but reducing attack surface is.** Internal identifiers make it easier for attackers to target specific endpoints, databases, or services.
2. **Generic labels are sufficient for evaluation.** A reviewer can understand "Worker #2 (AI) is called via Service Binding from Worker #1 (API)" without knowing the internal worker names.
3. **Public technology names are safe.** React, Hono, Astro, Baileys, PM2, Xendit, VAPID, k6 are public knowledge — using them as technology names is not a security risk.
4. **Automated enforcement is necessary.** Manual review is insufficient; an automated scan checks for internal identifier patterns before every push.

## Alternatives Considered

1. **No boundary documentation** — Rejected: inconsistent documentation would inevitably leak internal details.
2. **Boundary defined but not enforced** — Rejected: human error would cause leaks.
3. **Strict boundary with automated enforcement (chosen)** — Clear rules + automated scan = reliable enforcement.

## Consequences

**Positive:**
- Reviewers get comprehensive documentation without security risk.
- Automated scan provides a safety net against accidental leaks.
- The boundary is explicit and auditable.

**Negative:**
- Documentation requires translation from internal terminology to public-safe terminology.
- The automated scan may produce false positives (internal-sounding public terms).
- Some technical depth is lost (e.g., cannot show exact API contract).

**Mitigation for negatives:**
- Documentation guidelines provide clear translation rules (see Public/Private Boundary doc §3).
- False positives are reviewed manually before push.
- API contract details can be shared privately if needed.

## Security Impact

- **Medium risk reduced to low**: The boundary reduces attack surface by removing internal identifiers from public documentation.
- **Enforcement**: Automated scan checks for HL_* table names, internal subdomain patterns, UUID patterns, bucket names, namespace IDs, account/zone IDs, API key patterns, .env contents, worker names, binding names.
- **Failure mode**: If scan is bypassed, internal identifiers could leak. Mitigated by making the scan a pre-push gate.

## Review Condition

This ADR is reviewed when:
- A new internal identifier pattern is introduced (add to scan).
- A component is open-sourced (would cross the boundary).
- The scan produces consistent false positives (refine patterns).
