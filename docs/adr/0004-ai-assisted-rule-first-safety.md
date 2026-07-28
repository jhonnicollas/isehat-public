# ADR 0004 — AI-Assisted, Rule-First Safety

**Date**: 2026-07-28
**Status**: Accepted
**Decision makers**: iSehat founder, medical advisor

---

## Context

iSehat is a health product that includes an AI Clinical Copilot. Health AI carries unique risks:
- Incorrect medical advice could harm users.
- AI could prescribe medication incorrectly.
- AI could downgrade emergency severity, delaying care.
- AI could reassure users when they should seek immediate help.
- AI could leak other users' data (cross-user contamination).
- AI could be manipulated via prompt injection.

The team needed to decide how AI would be integrated safely. The options ranged from no AI (safest but least useful) to fully autonomous AI (most useful but highest risk).

## Decision

iSehat uses an **AI-assisted, rule-first safety** approach:

1. **Deterministic rules are the primary source of medical severity.** The rule engine (Sprint 1-4) determines measurement severity, status, and red flags. AI is never the sole source of severity.

2. **AI is layered behind deterministic safety rules.** Before any LLM call, a deterministic red-flag pre-check runs. If an emergency is detected, an emergency template is returned — no LLM freeform text.

3. **Every AI output passes through a 13-detector safety runtime.** Each detector checks for a specific violation type and takes action: block, rewrite, or flag.

4. **AI operating modes control what AI is allowed to do.** Three modes (standard, proactive, super_aktif) restrict AI capabilities. The default mode (standard) forbids diagnosis, prescription, dosage, and specialist equivalence claims.

5. **AI memory is context enrichment, not clinical proof.** Vectorize memory is used to provide context ("the user previously asked about X") but is never used as clinical evidence ("based on your memory, you have X").

6. **A mandatory medical disclaimer is attached to every AI output.** The missingDisclaimerDetector blocks any output without it.

7. **A medical reviewer is in the loop.** Before release, a medical reviewer audits 200 random AI outputs. Mode changes require medical reviewer approval.

## Rationale

1. **Patient safety is paramount.** In a health product, incorrect advice can cause real harm. The conservative default (standard mode) ensures AI assists but does not replace professional medical judgment.

2. **Deterministic rules are auditable.** Unlike AI outputs, deterministic rules can be reviewed line-by-line, tested exhaustively, and certified. They provide a reliable baseline that AI cannot undermine.

3. **The 13-detector runtime catches what rules miss.** Even with deterministic pre-checks, LLM outputs can contain subtle violations. The detectors provide defense-in-depth.

4. **Operating modes provide regulatory flexibility.** If regulations require more restrictive AI behavior, the mode can be changed without rewriting code. If regulations allow more permissive behavior, super_aktif mode is available.

5. **Emergency template prevents freeform AI in crises.** In an emergency, users need clear, deterministic guidance — not a creative AI response that might be wrong.

6. **Medical reviewer provides human oversight.** AI safety testing (283 tests) is comprehensive, but human review catches edge cases that automated tests miss.

## Alternatives Considered

1. **No AI (deterministic only)** — Rejected: reduces product value, users want AI-assisted guidance, competitors offer AI.
2. **Fully autonomous AI (no safety runtime)** — Rejected: unacceptable risk for a health product, regulatory non-compliance.
3. **AI with manual review only (no automated safety runtime)** — Rejected: does not scale, human review is too slow for real-time chat.
4. **AI with automated safety runtime but no operating modes** — Rejected: inflexible, cannot adapt to regulatory changes.
5. **AI-assisted, rule-first safety with operating modes (chosen)** — Conservative default, defense-in-depth, human oversight, regulatory flexibility.

## Consequences

**Positive:**
- Patient safety is prioritized over AI capability.
- Defense-in-depth (deterministic rules + 13 detectors + human review).
- Regulatory flexibility via operating modes.
- Auditable and testable (283 safety tests).
- Emergency handling is deterministic (template, not freeform).
- Medical disclaimer is always present (non-skippable).

**Negative:**
- AI is less capable in standard mode (cannot give diagnosis, prescription, dosage).
- The safety runtime adds latency (~50ms per detector check, but parallelizable).
- 13 detectors require maintenance (updating patterns, adding new violation types).
- Operating mode governance adds process overhead (medical reviewer approval).
- The 283-test safety suite requires ongoing execution and maintenance.

**Mitigation for negatives:**
- Standard mode is the safe default; proactive and super_aktif modes are available when appropriate.
- Safety runtime latency is parallelized and well within the 2s p95 target.
- Detector maintenance is part of the Sprint 6 development cycle.
- Mode governance is a feature, not a bug — it ensures deliberate, reviewed changes.
- Safety tests are automated and run before every phase gate and release.

## Security Impact

- **Positive**: AI cannot leak cross-user data (crossUserLeakDetector), cannot expose sensitive data without consent (sensitiveDataLeakDetector), cannot be manipulated by prompt injection (promptInjectionDetector + input sanitization).
- **Residual**: The safety runtime is only as good as its detectors. Novel attack vectors may not be covered.
- **Mitigation**: 100 adversarial prompt injection test cases, ongoing eval dataset (1000 cases), medical reviewer audit (200 outputs), and the ability to add new detectors as new violation types are discovered.

## Review Condition

This ADR is reviewed when:
- A new AI safety violation type is discovered (add a detector).
- Regulatory requirements change (adjust operating modes).
- A safety test fails in production (investigate root cause, strengthen detector).
- The evaluation dataset reveals systematic issues (update prompt templates, add rules).
- A medical reviewer audit identifies patterns (update detectors or rules).
