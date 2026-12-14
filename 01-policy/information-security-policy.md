# Information Security Policy (P1.0) — SiamFresh Market (fictional)

> 🇹🇭 Thai version: [information-security-policy-th.md](information-security-policy-th.md)

| Item | Value |
|---|---|
| Document ID | P1.0 |
| Version | 1.0 |
| Owner | CISO |
| Approved by | CEO, on behalf of the Board (fictional approval date: 15 Jan 2027) |
| Classification | Internal |
| Review | At least once a year, or after a major incident, law change or business change |
| Related documents | SBL01 Security Baseline, Risk Methodology, DRP, Incident Response Procedure |

## 1. Purpose
This policy sets SiamFresh Market's direction for protecting the confidentiality, integrity and availability (CIA) of its information, meeting Thai legal requirements, and keeping customer trust. It is the top-level document of the Information Security Management System (ISMS) based on ISO/IEC 27001:2022 (ISO/IEC 27002:2022 control 5.1).

## 2. Scope
All employees, contractors, interns and vendors, and all information and systems that SiamFresh owns or uses: the web shop and mobile API (cloud), ERP, customer database, Active Directory, file server, SaaS services and the delivery app of the logistics partner.

## 3. Roles and responsibilities (5.2, 5.3)
| Role | Responsibility |
|---|---|
| Board / Audit & Risk Committee | Approve risk appetite; receive the CISO's quarterly report |
| CEO | Approve this policy; provide budget and resources; accept High residual risks |
| CISO | Run the ISMS; maintain policies; lead risk assessment and incident response |
| CIO | Implement controls in IT operations and projects |
| DPO | Advise on PDPA; decide on breach notification to the PDPC |
| System and data owners | Classify information; approve access; accept Medium risks for their systems |
| All staff | Follow this policy; complete training; report incidents immediately |

Segregation of duties: no one may both request and approve their own access or change, and developers have no access to production.

## 4. Policy statements

### 4.1 Asset management and information classification (5.9, 5.12, 5.13)
- Every information asset is recorded in the asset inventory with an owner, reviewed every 6 months.
- Information is classified into 4 levels: **Public**, **Internal**, **Confidential** (e.g. financial data, contracts) and **Restricted** (customer personal data, credentials, encryption keys).
- Confidential and Restricted information must be encrypted in storage and in transit and must not be stored on personal devices.

### 4.2 Access control (5.15–5.18, 8.2, 8.5)
- Access follows **least privilege** and **need-to-know**, using role-based access control (RBAC).
- Every user has a unique account; shared accounts are not allowed.
- **Multi-factor authentication (MFA)** is required for remote access, cloud consoles, email and all privileged accounts.
- Privileged access is granted only for a defined task and recorded through Privileged Access Management (PAM).
- System owners review user access every quarter and privileged access every month. Access of leavers is removed within 24 hours.
- Password rules follow SBL01 (based on NIST SP 800-63B-4).

### 4.3 Acceptable use (5.10, 6.7, 7.10)
- Company systems are for business use; limited personal use is allowed if it does not affect work or security.
- Staff must not install unapproved software, disable security tools or upload company data to personal cloud or AI tools.
- Removable media for Confidential or Restricted data must be company-issued and encrypted.
- Remote work requires company devices, VPN and MFA.

### 4.4 Supplier and cloud security (5.19–5.23)
- Before contracting, vendors handling Confidential or Restricted data are assessed for security (e.g. ISO/IEC 27001 certificate or SOC 2 report).
- Contracts include confidentiality, a PDPA data processing agreement, security requirements, incident notification within 24 hours, SLA and **right to audit**.
- Vendor remote access is enabled only for approved change windows, via VPN + MFA + PAM, and is logged.
- Cloud services follow the shared responsibility model: SiamFresh remains accountable for its data and access configuration.
- Vendor performance and security are reviewed at least once a year.

### 4.5 Change management (8.31, 8.32)
- All changes to production (including vendor changes) need a change request, impact and risk assessment, testing in a non-production environment and approval by the Change Advisory Board (CAB).
- Emergency changes may be approved by the CIO and CISO and must be reviewed by the CAB within 2 working days.
- Development, test and production environments are separated. Real customer personal data must not be used for testing unless masked (8.11, 8.33).

### 4.6 Logging and monitoring (8.15, 8.16)
- Security events from servers, network devices, cloud and applications are sent to a central log/SIEM.
- Logs are protected from change and kept at least **90 days** online (Computer Crime Act traffic-data requirement) and 1 year in archive.
- The Security Analyst reviews alerts daily; critical alerts are handled under the incident procedure.

### 4.7 Backup and business continuity (8.13, 5.29, 5.30)
- Critical systems are backed up daily, with at least one copy offline or immutable to protect against ransomware.
- Restore tests are performed every quarter and recorded.
- Recovery targets (RTO and RPO) and test types follow the Disaster Recovery Plan.

### 4.8 Incident management (5.24–5.28, 6.8)
- Staff report suspected incidents to the help desk immediately.
- The CISO leads response: triage → containment → eradication → recovery → lessons learned.
- If personal data is breached and there is a risk to individuals' rights, the DPO notifies the PDPC **within 72 hours** of becoming aware, and notifies affected individuals without delay when the risk is high (PDPA section 37(4)).
- Evidence is collected and preserved with chain of custody.

### 4.9 Privacy and personal data protection (5.34, 5.31)
- Personal data is collected only for stated purposes, with a lawful basis, and kept no longer than needed (data minimisation and retention schedule).
- Data shared with third parties (e.g. logistics partner) is limited to what is necessary and covered by a data processing agreement.
- Transfers of personal data outside Thailand must meet PDPA cross-border transfer requirements.
- Data subject requests (access, correction, deletion, objection) are handled by the DPO within 30 days.

### 4.10 Security awareness and training (6.3)
- All staff complete security and PDPA training at onboarding and every year.
- Phishing simulations are run at least every quarter; staff who fail receive extra training.
- IT staff and developers receive role-based training (e.g. secure coding, OWASP Top 10).

## 5. Legal and regulatory requirements (5.31)
- Personal Data Protection Act B.E. 2562 (PDPA)
- Computer Crime Act B.E. 2550, amended (No. 2) B.E. 2560
- Electronic Transactions Act B.E. 2544 (as amended)
- Cybersecurity Act B.E. 2562 (if SiamFresh is later designated or serves critical information infrastructure)

*Legal references are as of December 2026 and should be checked against official sources before use.*

## 6. Compliance, exceptions and enforcement (5.36, 6.4)
- Compliance is checked through internal audit at least once a year and through continuous monitoring.
- Exceptions require a written request, a risk assessment, a compensating control, CISO approval and an expiry date (maximum 6 months).
- Violations may lead to disciplinary action under HR rules and, where applicable, legal action.

## 7. Review
The CISO reviews this policy at least once a year and submits changes to the CEO for approval. All versions are kept under version control in this repository.
