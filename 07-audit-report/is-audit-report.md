# IS Audit Report — SiamFresh Market (fictional)

| Item | Value |
|---|---|
| Audit period | TODO |
| Auditor | TODO (your name) |
| Audit type | IS audit (ITGC) |
| Criteria | P1.0 Information Security Policy, SBL01 Baseline, ISO 27002:2022 |

## 1. Executive summary
TODO: 3–5 sentences. Overall rating, number of findings by severity, most important recommendation.

## 2. Objective and scope
Objective: assess whether ITGCs over access, change management, backup and operations are designed and operating effectively.
Scope: web shop, ERP, customer database; period TODO.

## 3. Methodology
Risk-based approach (CISA Domain 1): planning → fieldwork (inquiry, observation, inspection, re-performance) → reporting → follow-up. Sampling: attribute sampling for compliance tests.

## 4. Findings

### Finding 1 — Administrator accounts without MFA (High)
- **Criteria:** BL-02 requires MFA for all admin accounts (ISO 27002 8.5).
- **Condition:** 7 of 10 sampled admin accounts had no MFA.
- **Cause:** MFA rollout covered only cloud console.
- **Effect:** Stolen passwords give full system access; risk R02 (score 20).
- **Recommendation:** Enforce MFA for all admin accounts within 30 days.
- **Management response:** TODO · Owner · Due date

### Finding 2 — TODO
(Use the same five parts.)

## 5. Follow-up
| Finding | Owner | Due | Status |
|---|---|---|---|
| 1 | IT Infra Manager | TODO | Open |
