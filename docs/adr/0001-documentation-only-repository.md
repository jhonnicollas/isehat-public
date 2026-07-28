# ADR 0001 — Documentation-Only Public Repository

**Date**: 2026-07-28
**Status**: Accepted
**Decision makers**: iSehat founder

---

## Context

iSehat is a health technology product with proprietary source code, infrastructure configuration, and sensitive user data. The team needs a public-facing repository for accelerator programs, partnership evaluations, and investor due diligence. However, exposing source code, secrets, or user data would pose unacceptable security and privacy risks.

The product consists of nine independently deployed components (3 frontend apps, 5 Cloudflare Workers, 1 VPS WhatsApp engine), each with its own codebase, configuration, and deployment lifecycle.

## Decision

The public repository will contain **documentation and product evidence only**. No source code, no configuration files, no secrets, no user data, and no internal identifiers will be included.

The repository will contain:
- 21 formal documents (product vision, PRD, SRS, architecture, security, AI safety, etc.)
- 4 Architecture Decision Records
- 7 governance files (LICENSE, NOTICE, SECURITY, CONTRIBUTING, CODE_OF_CONDUCT, CHANGELOG, .gitignore)
- 3 asset manifests (brand, diagrams, screenshots)
- 4 GitHub templates (bug report, feature request, security report, PR template)

## Rationale

1. **Security**: Source code exposure could reveal vulnerabilities, internal architecture, and implementation details that attackers could exploit.
2. **Privacy**: User data and health data must never be in a public repository.
3. **Proprietary**: The implementation is a competitive advantage. Documentation is sufficient for evaluation.
4. **Compliance**: Health data regulations require strict data handling that a public repo cannot provide.
5. **Practicality**: Reviewers can fully evaluate the product through documentation + live demo access without needing source code.

## Alternatives Considered

1. **Open-source the entire codebase** — Rejected: proprietary advantage, security risk, health data compliance.
2. **Open-source frontend only** — Rejected: still reveals API patterns, internal identifiers, and architecture details.
3. **Private repo with read-only access for reviewers** — Rejected: harder to share, no permanent evidence trail, access management overhead.
4. **Documentation-only public repo (chosen)** — Provides comprehensive evaluation material without security/privacy risk.

## Consequences

**Positive:**
- Reviewers can evaluate product without security risk.
- Permanent, version-controlled evidence trail.
- Easy to share (public link).
- No access management overhead.

**Negative:**
- Reviewers cannot inspect actual code quality.
- Documentation must be kept in sync with the product.
- Some reviewers may want code access (can be arranged privately).

**Mitigation for negatives:**
- Live demo access provides hands-on evaluation.
- Documentation is versioned and dated.
- Private code access can be arranged via ceo@isehat.biz.id.

## Security Impact

- **Low risk**: No secrets, code, or data in the public repo.
- **Residual risk**: Documentation may inadvertently reveal internal patterns. Mitigated by automated identifier scan before every push.
- **Scan coverage**: HL_* table names, internal subdomains, D1 UUIDs, R2 bucket names, KV namespace IDs, Cloudflare account/zone IDs, API key patterns, .env contents, internal worker names, internal binding names.

## Review Condition

This ADR is reviewed when:
- The product open-sources any component (would require a new ADR).
- Regulatory requirements change.
- The competitive landscape shifts significantly.
