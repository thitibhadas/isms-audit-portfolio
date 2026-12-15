# Disaster Recovery Plan (DRP) — SiamFresh Market (fictional)

| Item | Value |
|---|---|
| Version | 1.0 |
| Approved | CEO, 30 Jun 2026 (fictional) |
| Owner | CIO (DRP lead); CISO (security incidents) |
| Parent policy | P1.0 section 4.7 |
| Standards used | ISO/IEC 27002:2022 controls 5.29, 5.30, 8.13, 8.14; ISO 22301:2019; NIST SP 800-34 Rev. 1 |
| Review and test | Plan reviewed yearly; tests as in section 7 |

The DRP is part of the wider contingency plan (incident response plan + DRP + business continuity plan). It covers the IT recovery of critical systems after a disaster such as ransomware, a cloud region outage, fire or flood.

## 1. Business Impact Analysis (BIA)
| Priority | System | Business process | MTD | RTO | RPO | Loss per hour of downtime |
|---|---|---|---|---|---|---|
| 1 | Web shop + mobile API | Online orders (~95% of revenue) | 8 h | 4 h | 15 min | ~300,000 THB at peak |
| 2 | Customer database | Order processing, customer service | 8 h | 4 h | 15 min | (included in web shop) |
| 3 | ERP | Stock, delivery, accounting | 24 h | 12 h | 1 h | ~50,000 THB |
| 4 | Active Directory | Staff login | 24 h | 12 h | 24 h | Indirect |
| 5 | File server | Office documents | 72 h | 48 h | 24 h | Low |

MTD = maximum tolerable downtime; RTO = recovery time objective (must be shorter than MTD); RPO = recovery point objective (maximum data loss).

## 2. DRP team
| Role | Person | Duties |
|---|---|---|
| DRP lead | CIO | Declare disaster, lead recovery, report to CEO |
| Infrastructure recovery | IT Infrastructure Manager + 3 admins | Restore servers, network, backups |
| Application recovery | Application Manager + vendor WebCo | Restore web shop and ERP, test functions |
| Security | CISO + Security Analyst | Contain attacks, preserve evidence, check clean restore |
| Business | COO, CFO, CMO | Decide manual workarounds, approve go-live |
| Legal and privacy | DPO | PDPC notification if personal data is affected |
| Communication | CMO | Customer and media messages |
| External | Cloud provider, WebCo, insurer, police (if crime) | Support under contract |

## 3. Emergency plan (first 1 hour)
1. Anyone who sees a disaster reports to the help desk; for fire, follow building evacuation first.
2. The IT Infrastructure Manager assesses within 30 minutes and calls the DRP lead.
3. The CIO declares a disaster if the expected outage is longer than the RTO, and activates the call tree.
4. For a cyber attack, the CISO isolates affected systems before recovery starts (do not restore onto infected systems).

## 4. Backup plan
| Item | Arrangement |
|---|---|
| Backup type | Daily full backup of ERP and file server; database transaction logs every 15 minutes; web shop snapshot every hour |
| Copies (3-2-1) | 3 copies, 2 media types, 1 off-site; one copy immutable (cannot be changed or deleted for 30 days) |
| Retention | Daily 30 days, monthly 12 months (grandfather-father-son) |
| Alternate site | **Warm site** in a second cloud region: web shop and DB replicas ready; ERP restored from backup |
| Encryption | All backups encrypted; keys stored separately from backups |

## 5. Recovery plan (order follows BIA priority)
1. Confirm the cause is contained (CISO sign-off for cyber incidents).
2. Fail over web shop and customer DB to the warm site (target 4 hours).
3. Restore ERP from the latest clean backup to the warm site (target 12 hours); re-enter orders from the web shop for the gap.
4. Restore Active Directory, then the file server.
5. Business owners test key functions (place order, payment, delivery booking) and approve go-live.
6. Return to the primary site when it is repaired, in a planned change window.

## 6. Manual workarounds while systems are down
- Customer service takes urgent orders by phone and LINE Official Account using a paper/spreadsheet form.
- Warehouse uses the last printed stock list; delivery uses the logistics partner's app directly.

## 7. Test plan
| Test type | How | Frequency |
|---|---|---|
| Checklist | Team reviews the plan and contact list | Every quarter |
| Restore test | Restore one critical backup and verify data | Every quarter |
| Simulation (tabletop) | Walk through a ransomware scenario | Twice a year |
| Parallel | Run web shop at warm site alongside primary | Yearly |
| Full interruption | Switch production to warm site | Only after parallel tests succeed, with CEO approval |

## 8. Residual risk
Climate-related risk to the single on-premises server room (R13, Medium) is reduced by temperature and water-leak monitoring and by moving critical workloads to the cloud warm site. Remaining financial impact of a long outage is transferred through cyber insurance.
