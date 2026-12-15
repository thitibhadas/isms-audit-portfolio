# Risk Methodology — SiamFresh Market (fictional)

Based on ISO 31000:2018, ISO/IEC 27005:2022 and the ISACA risk concepts (appetite, tolerance, capacity).

## 1. Process
1. **Identify** assets, threats and vulnerabilities, and write each risk as a scenario.
2. **Analyse** likelihood and impact on a 1–5 scale. Risk score = Likelihood × Impact.
3. **Evaluate** the score against risk appetite and tolerance.
4. **Treat** each risk: Mitigate, Transfer (e.g. cyber insurance), Avoid, or Accept.
5. **Monitor and report** in the risk register; every risk has an owner. The CISO reports to the Audit & Risk Committee every quarter.

## 2. Likelihood scale
| Score | Level | Meaning |
|---|---|---|
| 1 | Rare | Less than once in 5 years |
| 2 | Unlikely | Once in 2–5 years |
| 3 | Possible | About once a year |
| 4 | Likely | Several times a year |
| 5 | Almost certain | Monthly or more |

## 3. Impact scale
| Score | Level | Financial | Customers and data | Service |
|---|---|---|---|---|
| 1 | Negligible | < 100,000 THB | No personal data affected | < 1 hour downtime |
| 2 | Minor | 0.1–1 MTHB | < 100 records | 1–4 hours |
| 3 | Moderate | 1–5 MTHB | 100–1,000 records | 4–24 hours |
| 4 | Major | 5–10 MTHB | 1,000–10,000 records; PDPC notification | 1–3 days |
| 5 | Severe | > 10 MTHB | > 10,000 records; media coverage | > 3 days |

## 4. Risk levels, appetite and tolerance
| Score | Level | ISACA zone | Required action | Who can accept |
|---|---|---|---|---|
| 1–7 | Low | Acceptable (within appetite) | Accept or monitor | System owner |
| 8–14 | Medium | Unacceptable but within tolerance | Treatment plan within 90 days | CIO / CISO |
| 15–25 | High | Really unacceptable (beyond tolerance) | Treat within 30 days; report to the Committee | CEO only |

**Risk appetite:** SiamFresh accepts Low risks.
**Risk tolerance:** Medium risks are tolerated for a limited time only, with an owner and a dated treatment plan.
**Risk capacity:** a single loss above 30 MTHB (about 5% of yearly revenue) would threaten the business, so no risk with a possible loss of that size may be accepted.

## 5. Evidence and revisions
Scores are reviewed at least every quarter and whenever new evidence appears. Every change is recorded with its reason and sources in [scoring-rationale.md](scoring-rationale.md).

## 6. Current and residual risk
Scores in the register are **current** risk: likelihood and impact with existing controls in place. (Inherent risk would assume no controls at all; it is not scored here.) After new controls are implemented, the owner re-scores the risk to record **residual** risk. Residual High risks need CEO acceptance; remaining exposure may be transferred through cyber insurance.
