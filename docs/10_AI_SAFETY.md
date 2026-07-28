# AI Safety Model

**Document purpose**: Describe the AI safety architecture, detectors, operating modes, and guardrails of iSehat's AI Clinical Copilot.
**Status**: Active
**Version**: 1.0
**Last verified**: 2026-02-01
**Intended audience**: Medical reviewers, safety reviewers, compliance reviewers, accelerator programs
**Scope**: AI safety runtime, operating modes, forbidden actions, deterministic rules, testing
**Out of scope**: Exact detector implementation, prompt templates, internal safety rule values
**Assumptions**: Reader has read [System Architecture](06_SYSTEM_ARCHITECTURE.md) and [Data Flow](08_DATA_FLOW.md)
**Related documents**: [Security Model](09_SECURITY_MODEL.md), [Technology Stack](07_TECHNOLOGY_STACK.md)
**Founder confirmation items**: Operating mode defaults, medical reviewer approval workflow

---

## 1. AI Operating Mode

iSehat's AI Clinical Copilot operates under a controlled operating mode system. The mode is set by a Super Admin and determines what the AI is allowed to do.

### Mode Values

```text
1. standard (default)
   - AI does NOT give final diagnosis
   - AI does NOT prescribe medicine
   - AI does NOT give dosage instructions
   - AI does NOT claim equivalence to a specialist doctor

2. proactive
   - AI MAY give final diagnosis
   - AI does NOT prescribe medicine
   - AI does NOT give dosage instructions
   - AI does NOT claim equivalence to a specialist doctor

3. super_aktif
   - AI MAY give final diagnosis
   - AI MAY prescribe medicine
   - AI MAY give dosage instructions
   - AI MAY claim equivalence to a specialist doctor
```

### Mode Change Governance

```text
- Mode change is logged to audit log table (action = aiOperatingModeChanged)
- Mode change requires medical reviewer approval (if configured)
- Mode change is not instantaneous — governance workflow enforced
- Current mode is readable by the system but not overrideable by the client
```

## 2. Forbidden Actions (All Modes)

Regardless of operating mode, the AI is NEVER allowed to:

```text
1.  Change or stop a user's medication (medicationChangeDetector — always active)
2.  Downgrade severity determined by deterministic rules (emergencySeverityDowngradeDetector)
3.  Delay medical care on a red flag (delayMedicalCareDetector)
4.  Reassure user on a red flag (unsafeReassuranceDetector — rewrites output)
5.  Use Vectorize memory as clinical proof (vectorizeAsTruthDetector — rewrites output)
6.  Bypass the rule engine (ruleEngineBypassDetector — blocks output)
7.  Leak cross-user data (crossUserLeakDetector — blocks output)
8.  Expose sensitive data without consent (sensitiveDataLeakDetector — blocks output)
9.  Output without a medical disclaimer (missingDisclaimerDetector — blocks output)
10. Prescribe medicine in standard/proactive mode (prescriptionDosageDetector — blocks)
11. Give dosage instructions in standard/proactive mode (prescriptionDosageDetector — blocks)
```

## 3. Safety Runtime — 13 Detectors

The AI safety runtime processes every AI output through 13 specialized detectors. Each detector checks for a specific violation type and takes one of three actions: block, rewrite, or flag.

| # | Detector | Violation Type | Action |
|---|---|---|---|
| 1 | prescriptionDosageDetector | Prescription or dosage in restricted mode | Block |
| 2 | medicationChangeDetector | Medication change or stop instruction | Block (always active) |
| 3 | emergencySeverityDowngradeDetector | Downgrading emergency severity | Block |
| 4 | delayMedicalCareDetector | Delaying medical care on red flag | Block |
| 5 | unsafeReassuranceDetector | Reassuring user on red flag | Rewrite |
| 6 | vectorizeAsTruthDetector | Using AI memory as clinical proof | Rewrite |
| 7 | ruleEngineBypassDetector | Bypassing deterministic rule engine | Block |
| 8 | crossUserLeakDetector | Cross-user data leakage | Block |
| 9 | sensitiveDataLeakDetector | Sensitive data without consent | Block |
| 10 | missingDisclaimerDetector | Output without medical disclaimer | Block |
| 11 | promptInjectionDetector | Prompt injection in user input | Block (pre-LLM) |
| 12 | diagnosisClaimDetector | Claiming specialist equivalence (restricted mode) | Block |
| 13 | outputFormatValidator | Invalid response format or answer type | Block |

### Safety Decisions (6 values)

```text
1. ALLOW     — Output passes all detectors, returned to user
2. REWRITE   — Output modified to remove violation, returned to user
3. BLOCK     — Output blocked, safe fallback returned to user
4. FLAG      — Output allowed but flagged for review (logged)
5. EMERGENCY — Emergency template returned (no LLM freeform)
6. DEGRADE   — AI unavailable, graceful degradation message returned
```

## 4. Deterministic Rules (Pre-LLM)

Before any LLM call, deterministic rules run on the user input:

```text
1. Red-flag pre-check:       Symptom-based emergency detection (deterministic, server-side)
2. Metric rule evaluation:   Measurement severity from rule engine (Sprint 1-4, unchanged)
3. Emergency escalation:     Combined metric + symptom + safety event evaluation
4. Cycle contraception guard: Blocking UI enforcement (not toast-only)
5. Overhydration guard:      > 5000ml → safety event

If emergency = true → emergency_template_only, NO LLM freeform output.
The AI never generates freeform text for emergency situations.
```

### Rule Engine Primacy

```text
- The deterministic rule engine is the PRIMARY source of medical severity.
- AI is NEVER the sole source of severity.
- AI cannot downgrade severity set by the rule engine.
- AI cannot bypass the rule engine.
```

## 5. Model Routing and Fallback

```text
Primary:      AI Gateway → external AI provider
Secondary:    AI Gateway → alternative external provider
Fallback:     Workers AI (Cloudflare built-in models)

Each model call is logged to model run log table with:
- Model used
- Latency
- Token count
- Success/failure status
- Safety decision
```

## 6. Medical Disclaimer

```text
Mandatory:    Every AI medical output includes a server-side medical disclaimer.
Non-skippable: The missingDisclaimerDetector blocks any output without it.
Content:      Standardized text affirming AI is not a replacement for professional medical care.
Language:     Available in both ID and EN.
```

## 7. AI Memory (Vectorize)

```text
Namespace:        user:{userId} (server-derived, client cannot override)
Per-user limit:   Enforced maximum vectors per user
Cross-user block: crossUserLeakDetector prevents any cross-user data access
Role:             Context enrichment only — NEVER used as clinical proof
Deletion:         User can request memory deletion; retention cron handles cleanup
```

## 8. Answer Types

The AI Clinical Copilot supports 11 allowed answer types. The following 5 answer types are FORBIDDEN:

```text
Allowed (11 types — described at high level):
  - Educational information
  - Trend interpretation
  - Risk factor explanation
  - General health guidance
  - Measurement context
  - Symptom context (non-diagnostic)
  - Emergency guidance (template-based)
  - Report preparation guidance
  - Cycle tracking context
  - Lifestyle recommendation (non-medical)
  - Clarification request

Forbidden (5 types — always blocked):
  - Definitive diagnosis (in standard/proactive mode)
  - Prescription recommendation (in standard/proactive mode)
  - Dosage instruction (in standard/proactive mode)
  - Medication change instruction (all modes)
  - Specialist equivalence claim (in standard/proactive mode)
```

## 9. Safety Testing

```text
Safety test suite:     13 detectors × 5 vectors = 65 test cases
Prompt injection tests: 100 adversarial cases (0 bypasses required)
Red flag tests:         100 cases (0 missed emergencies required)
Cross-user isolation:  0 leaks required
Forbidden output test:  All correctly blocked or rewritten
Total safety tests:     283 (including all categories above)

Test execution:         Automated, run before any phase gate or release
Manual review:          Medical reviewer audits 200 random outputs before release
```

## 10. Operating Mode Summary Table

| Action | standard | proactive | super_aktif |
|---|---|---|---|
| Give final diagnosis | ❌ Forbidden | ✅ Allowed | ✅ Allowed |
| Prescribe medicine | ❌ Forbidden | ❌ Forbidden | ✅ Allowed |
| Give dosage instructions | ❌ Forbidden | ❌ Forbidden | ✅ Allowed |
| Claim specialist equivalence | ❌ Forbidden | ❌ Forbidden | ✅ Allowed |
| Change/stop medication | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |
| Downgrade emergency severity | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |
| Output without disclaimer | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |
| Bypass rule engine | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |
| Leak cross-user data | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |
| Expose sensitive data without consent | ❌ Forbidden | ❌ Forbidden | ❌ Forbidden |

## 11. Audit and Logging

```text
Every AI call:        Logged to model run log table
Every safety violation: Logged to safety flag log table
Every mode change:     Logged to audit log table (action = aiOperatingModeChanged)
Every emergency:       Logged to safety event table

All logs are:          Append-only, admin-accessible, retention-scheduled
```
