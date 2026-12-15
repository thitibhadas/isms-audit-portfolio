# NIST CSF 2.0 Gap Assessment — SiamFresh Market (fictional)

Assessment of all **6 functions and 22 categories** of the NIST Cybersecurity Framework 2.0 (CSWP 29, February 2024). Data: [nist-csf2-gap.csv](nist-csf2-gap.csv).

**Assessment date:** February 2026, before the P1.0 policy was approved (31 Mar 2026). The Current Profile therefore describes SiamFresh before its ISMS started.

**Scoring:** each category is scored 1–4 using the CSF Tier names as a maturity scale: 1 Partial, 2 Risk Informed, 3 Repeatable, 4 Adaptive. (In CSF 2.0, Tiers describe an organisation's overall risk governance; using them per category is a common simplification for a gap assessment.) **Current Profile** = today, **Target Profile** = 12 months.

## Summary by function
| Function | Categories | Avg. current | Avg. target | High-priority gaps |
|---|---|---|---|---|
| Govern (GV) | 6 | 1.3 | 3.0 | 4 |
| Identify (ID) | 3 | 1.3 | 3.0 | 1 |
| Protect (PR) | 5 | 1.6 | 3.2 | 3 |
| Detect (DE) | 2 | 1.0 | 3.0 | 2 |
| Respond (RS) | 4 | 1.2 | 3.0 | 2 |
| Recover (RC) | 2 | 1.0 | 3.0 | 1 |
| **Total** | **22** | **1.3** | **3.0** | **13** |

## Key findings
1. **Govern and Detect are weakest.** There was no approved policy, risk appetite or board reporting, and logs are not centralised. Without these, other controls cannot be managed or proven.
2. **Identity is the largest single Protect gap.** MFA is missing for most admins (PR.AA), which links to the two highest risks (R02 phishing, R01 SQL injection used with stolen credentials).
3. **Respond and Recover are untested.** There is no incident plan, no PDPC 72-hour process and no restore test, so a ransomware or data breach would be handled ad hoc.

## Roadmap (12 months)
| Quarter | Focus | Main actions |
|---|---|---|
| Q1 | Govern | Approve P1.0 and risk methodology; CISO reporting line; vendor clauses |
| Q2 | Protect | MFA and PAM; SBL01 baseline; patch SLA; awareness programme |
| Q3 | Detect + Respond | Central SIEM with 90-day retention; incident procedure; tabletop exercise |
| Q4 | Recover + review | DRP restore tests; re-assess Current Profile; internal audit |
