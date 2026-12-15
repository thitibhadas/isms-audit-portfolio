# Threat ↔ Control ↔ ISO/IEC 27002:2022 Mapping — SiamFresh Market (fictional)

Every risk in the [risk register](../03-risk/risk-register.csv) has at least one preventive control, and High risks also have a detective or corrective control. Layer tags: CIO (management), DC (data centre/operations), DB (database), App (application), OS (operating system/identity), Net (network), Law (legal/compliance), Audit.

| Risk | Threat | Control type | Control (to-be) | ISO 27002:2022 | Layer | Owner |
|---|---|---|---|---|---|---|
| R01 | SQL injection | Preventive | Parameterised queries and secure code review | 8.28 | App | Application Manager |
| R01 | SQL injection | Detective | WAF alerts sent to SIEM | 8.16 | Net | IT Infra Manager |
| R02 | Phishing / credential theft | Preventive | MFA for all admin and email accounts | 8.5 | OS | IT Infra Manager |
| R02 | Phishing / credential theft | Preventive | Awareness training and quarterly phishing simulation | 6.3 | CIO | CISO |
| R02 | Phishing / credential theft | Detective | SIEM alerts for unusual admin logins (new country or device, repeated MFA failures, login outside working hours) | 8.16 | OS | Security Analyst |
| R03 | Ransomware | Preventive | EDR on all servers and laptops | 8.7 | OS | IT Infra Manager |
| R03 | Ransomware | Corrective | Immutable offline backup; quarterly restore test | 8.13 | DB | IT Infra Manager |
| R04 | Unapproved vendor change | Preventive | Change request with CAB approval | 8.32 | DC | Application Manager |
| R04 | Unapproved vendor change | Preventive | Vendor access via PAM only during approved window | 8.2; 5.22 | OS | IT Infra Manager |
| R05 | Late PDPA breach notification | Corrective | Incident response procedure with 72-hour PDPC notice | 5.24; 5.26 | Law | CISO / DPO |
| R05 | Late PDPA breach notification | Preventive | Yearly incident tabletop exercise | 5.27 | CIO | CISO |
| R06 | DDoS | Preventive | Cloud DDoS protection; capacity test before campaigns | 8.6; 8.20 | Net | IT Infra Manager |
| R06 | DDoS | Detective | Traffic anomaly alerts to SIEM during campaigns | 8.16 | Net | Security Analyst |
| R07 | Insider data export | Preventive | DLP on email and endpoints | 8.12 | DB | CISO |
| R07 | Insider data export | Detective | Database activity monitoring; quarterly access review | 8.16; 5.18 | DB | CISO |
| R08 | Cloud misconfiguration | Preventive | Cloud security baseline | 5.23; 8.9 | DC | IT Infra Manager |
| R08 | Cloud misconfiguration | Detective | Monthly cloud configuration scan | 8.9 | DC | Security Analyst |
| R09 | Unpatched vulnerability | Corrective | Patch SLA (critical 14 days, high 30 days) | 8.8 | OS | IT Infra Manager |
| R09 | Unpatched vulnerability | Detective | Monthly vulnerability scan | 8.8 | OS | Security Analyst |
| R10 | Leaver account misuse | Preventive | HR-IT leaver workflow; removal within 24 hours | 5.18; 6.5 | OS | HR Manager |
| R11 | Partner data leak | Preventive | PDPA data processing agreement; minimum data sharing | 5.20; 5.34 | Law | COO / DPO |
| R12 | Insufficient logs | Detective | Central log/SIEM with 90-day retention | 8.15 | OS | CISO |
| R13 | Flood, heat or power failure | Detective | Temperature and water-leak monitoring in server room | 7.5; 7.11 | DC | IT Infra Manager |
| R13 | Flood, heat or power failure | Corrective | Move critical workloads to cloud warm site; tested DRP | 5.30 | DC | IT Infra Manager |
| R14 | Real data in testing | Preventive | Data masking for test environments | 8.11; 8.33 | DB | Application Manager |
| R15 | Customer data in public AI tools | Preventive | AI acceptable-use rule; approved enterprise AI tool | 5.10 | CIO | CISO |
| R16 | Web skimming | Preventive | Use the gateway-hosted payment page so card data never passes through SiamFresh pages | 8.26 | App | Application Manager |
| R16 | Web skimming | Preventive | Script inventory; Content Security Policy allowlist and Subresource Integrity on checkout pages | 8.28; 5.21 | App | Application Manager |
| R16 | Web skimming | Detective | Weekly tamper detection of payment-page scripts and HTTP headers, alerts to SIEM | 8.16 | App | Security Analyst |
| R16 | Web skimming | Corrective | 3-D Secure 2 and gateway fraud screening limit misuse of stolen cards | 8.26 | App | CFO / Application Manager |
| All | Policy not followed | Detective | Yearly internal audit of ISMS | 5.35; 5.36 | Audit | Internal Audit |
