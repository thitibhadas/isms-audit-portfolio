# Threat ↔ Control ↔ ISO/IEC 27002:2022 Mapping

Every threat in the risk register must appear here with at least one control. Layer tags follow the IS654 course: CIO, DC, DB, App, OS, Net, Law, Audit.

| Threat | Control type | Control | ISO 27002:2022 | Layer | Owner |
|---|---|---|---|---|---|
| SQL injection | Preventive | Parameterised queries, secure coding | 8.28 | App | Application Manager |
| SQL injection | Detective | WAF alerts to SIEM | 8.16 | Net | IT Infra Manager |
| Phishing | Preventive | Awareness training + phishing simulation | 6.3 | CIO | CISO |
| Phishing | Preventive | MFA | 8.5 | OS | IT Infra Manager |
| Ransomware | Corrective | Immutable backup + restore test | 8.13 | DB | IT Infra Manager |
| Vendor change | Preventive | Change management with CAB | 8.32 | DC | Application Manager |
| Data breach | Corrective | Incident response, PDPC notice | 5.26 | Law | CISO |

TODO: add rows for every new risk you add.
