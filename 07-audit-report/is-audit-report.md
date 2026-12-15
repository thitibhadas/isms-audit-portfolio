# IS Audit Report — SiamFresh Market (fictional)

| Item | Value |
|---|---|
| Report no. | IA-2026-01 |
| Audit period | 1 Jul – 30 Nov 2026 (fieldwork 1–14 Dec 2026) |
| Report date | 15 Dec 2026 |
| Auditor | Thitibhada Sukitkanaporn (independent IS auditor, fictional engagement) |
| Audit type | IS audit of IT general controls (ITGC) |
| Distribution | CEO, Audit & Risk Committee, CIO, CISO |
| Criteria | P1.0 Information Security Policy, SBL01 Security Baseline, ISO/IEC 27002:2022, PDPA, Computer Crime Act |

## 1. Executive summary
Overall rating: **Needs improvement.** SiamFresh has started its ISMS, but key IT general controls are not yet operating. We raised **8 findings: 5 High, 3 Medium.** The most urgent issues are missing MFA on administrator accounts, late patching, vendor changes made without approval, backups that have never been restore-tested, and a production web server that runs Telnet and FTP. These link directly to the highest risks in the risk register (R02, R09, R04, R03). Automated baseline testing showed **7 of 14 checks passed (50%)**: the ERP server passed all checks, and the web server failed all seven (findings F1, F2, F5, F6 and F8).

## 2. Objective and scope
**Objective:** give the Audit & Risk Committee independent assurance on whether ITGCs over access, change management, operations, backup and logging are designed and operating effectively.
**In scope:** web shop and mobile API (cloud), customer database, ERP, Active Directory.
**Out of scope:** payment gateway (third party), physical security of the warehouse.

## 3. Methodology
Risk-based approach (ISACA ITAF, CISA Domain 1): planning → fieldwork → reporting → follow-up.
- **Techniques:** inquiry, inspection of records, observation, re-performance, and automated testing with [`tools/baseline_check.py`](../tools/baseline_check.py) (results: [baseline-check-results.md](baseline-check-results.md)).
- **Sampling:** attribute sampling for compliance tests (e.g. 25 of 112 production changes, 20 of 31 leavers, 10 of 14 admin accounts). Sample records: [change-sample.csv](evidence/change-sample.csv) and [leaver-sample.csv](evidence/leaver-sample.csv) (fictional data).
- **Severity:** High = control missing for a High risk or a legal requirement; Medium = control partly working; Low = improvement opportunity.

## 4. Findings

### F1 — Administrator accounts without MFA (High)
- **Criteria:** P1.0 §4.2 and SBL01 BL-02 require MFA for all privileged accounts (ISO 27002 8.5).
- **Condition:** 7 of 10 sampled administrator accounts had no MFA (web-server-01 baseline check: 3 of 10 with MFA).
- **Cause:** MFA was enabled only for the cloud provider console; SSH logins to cloud servers and on-premises Active Directory admin accounts were not included.
- **Effect:** a stolen password gives full control of servers and customer data (risk R02, score 20).
- **Recommendation:** enforce MFA for all administrator and email accounts within 30 days; block login without MFA.
- **Management response:** Agreed. Owner: IT Infrastructure Manager. Due: 28 Feb 2027.

### F2 — Critical patches applied late (High)
- **Criteria:** SBL01 BL-05: critical patches within 14 days (ISO 27002 8.8).
- **Condition:** web-server-01 had a missing critical patch released 21 days earlier.
- **Cause:** no patch SLA or vulnerability scanning. On-premises Windows servers get monthly Windows Update, but the cloud Linux web servers are patched by WebCo only when it has time.
- **Effect:** known vulnerabilities can be exploited (risk R09, score 16).
- **Recommendation:** adopt the patch SLA, run monthly vulnerability scans, and report overdue patches to the CISO.
- **Management response:** Agreed. Owner: IT Infrastructure Manager. Due: 31 Mar 2027.

### F3 — Vendor changes made without approval (High)
- **Criteria:** P1.0 §4.4 and §4.5: all production changes need a change request and CAB approval; vendor access only in approved windows (ISO 27002 8.32, 5.22).
- **Condition:** 9 of 25 sampled production changes to the web shop (36%) were made by vendor WebCo with no change request ([change-sample.csv](evidence/change-sample.csv)). WebCo has a permanent admin account.
- **Cause:** the vendor contract has no change-management clause, and no one reviews vendor activity.
- **Effect:** untested or malicious changes could cause outages or data leaks (risk R04).
- **Recommendation:** disable WebCo's permanent account, grant access through PAM per approved change, and add change-management and right-to-audit clauses to the contract.
- **Management response:** Agreed. Owner: Application Manager. Due: 31 Mar 2027.

### F4 — Backups never restore-tested (High)
- **Criteria:** P1.0 §4.7 and SBL01 BL-08: quarterly restore tests and an immutable copy (ISO 27002 8.13).
- **Condition:** no restore test record exists for the audit period; all backups are on an online NAS reachable from the domain.
- **Cause:** backup responsibility was not assigned and the DRP was only approved on 30 Jun 2026.
- **Effect:** ransomware could encrypt backups too, and recovery may fail (risk R03, score 15).
- **Recommendation:** create an immutable off-site copy and perform and record a restore test every quarter.
- **Management response:** Agreed. Owner: IT Infrastructure Manager. Due: 31 Mar 2027.

### F5 — Log retention below legal minimum (Medium)
- **Criteria:** SBL01 BL-06 and P1.0 §4.6: keep logs at least 90 days and send them to the central log (Computer Crime Act; ISO 27002 8.15).
- **Condition:** web-server-01 keeps logs for 30 days only.
- **Cause:** default log settings were never changed.
- **Effect:** incidents cannot be investigated and the company may not meet traffic-data retention duties (risk R12).
- **Recommendation:** set retention to at least 90 days and forward logs to the SIEM.
- **Management response:** Agreed. Owner: CISO. Due: 28 Feb 2027.

### F6 — Weak TLS and long certificate validity (Medium)
- **Criteria:** SBL01 BL-03 and BL-04: TLS 1.2/1.3 only; certificates valid for 200 days or less with auto-renewal (ISO 27002 8.24).
- **Condition:** web-server-01 accepts TLS 1.0; its certificate is valid for 379 days with no auto-renewal.
- **Cause:** server built from an old template.
- **Effect:** weaker encryption for customer sessions; risk of outage when the certificate expires.
- **Recommendation:** disable TLS 1.0/1.1 and enable automatic certificate renewal.
- **Management response:** Agreed. Owner: IT Infrastructure Manager. Due: 28 Feb 2027.

### F7 — Leaver access not removed on time (Medium)
- **Criteria:** P1.0 §4.2: access of leavers removed within 24 hours (ISO 27002 5.18).
- **Condition:** 4 of 20 sampled leavers (20%) still had active accounts 3 to 15 days after leaving ([leaver-sample.csv](evidence/leaver-sample.csv)).
- **Cause:** HR informs IT by email, and requests are sometimes missed.
- **Effect:** former staff could access systems (risk R10).
- **Recommendation:** automatic HR-to-IT leaver workflow and a monthly reconciliation of active accounts against the HR list.
- **Management response:** Agreed. Owner: HR Manager with IT Infrastructure Manager. Due: 30 Apr 2027.

### F8 — Web server not hardened to baseline (High)
- **Criteria:** SBL01 BL-01 (password settings per NIST SP 800-63B-4) and BL-07 (disable unused services) (ISO 27002 5.17, 8.9).
- **Condition:** web-server-01 runs Telnet and FTP, which are not on the approved service list and send passwords in clear text. Its password settings allow 8-character passwords without MFA, force a change every 90 days and do not check a breached-password blocklist.
- **Cause:** same as F6: the server was built from an old template, and no one checks new servers against SBL01 before go-live.
- **Effect:** an attacker who captures or guesses an admin password can take over the server that serves customer data (risks R02 and R08).
- **Recommendation:** disable Telnet and FTP (use SSH and SFTP), apply BL-01 password settings, rebuild servers from a hardened image, and run `baseline_check.py` before go-live and every month.
- **Management response:** Agreed. Owner: IT Infrastructure Manager. Due: 31 Jan 2027.

## 5. Follow-up plan
| Finding | Severity | Owner | Due | Status |
|---|---|---|---|---|
| F1 Admin MFA | High | IT Infrastructure Manager | 28 Feb 2027 | Open |
| F2 Patching | High | IT Infrastructure Manager | 31 Mar 2027 | Open |
| F3 Vendor changes | High | Application Manager | 31 Mar 2027 | Open |
| F4 Restore tests | High | IT Infrastructure Manager | 31 Mar 2027 | Open |
| F5 Log retention | Medium | CISO | 28 Feb 2027 | Open |
| F6 TLS and certificate | Medium | IT Infrastructure Manager | 28 Feb 2027 | Open |
| F7 Leaver access | Medium | HR Manager | 30 Apr 2027 | Open |
| F8 Server hardening | High | IT Infrastructure Manager | 31 Jan 2027 | Open |

The auditor will re-test each finding after its due date and report closure to the Audit & Risk Committee.
