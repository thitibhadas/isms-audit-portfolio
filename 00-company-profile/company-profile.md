# Company Profile — SiamFresh Market Co., Ltd. (fictional)

> 🇹🇭 Thai version: [company-profile-th.md](company-profile-th.md)
> Disclaimer: SiamFresh Market is a fictional company created for learning purposes.

## 1. Business
| Item | Detail |
|---|---|
| Founded | 2019, Bangkok |
| Business | Online grocery retailer: orders via web shop and mobile app, same-day delivery in Bangkok and vicinity |
| Employees | 180 (head office 60, warehouse and delivery 120) |
| Revenue | ~600 MTHB per year, ~95% from online channels |
| Customers | ~200,000 registered customers |
| Objective (next 3 years) | Expand to Chiang Mai and Khon Kaen; open a partner marketplace for local farms |

**Why information security matters**
- The company holds personal data of ~200,000 customers (name, phone, address, order history), so it must comply with the PDPA.
- ~95% of revenue depends on the web shop; one hour of downtime at peak time loses about 300,000 THB in orders.
- Card payments go through an external payment gateway; SiamFresh does not store card numbers.
- An external vendor maintains the web shop, which creates third-party and change-management risk.

**Strategic role of IT (McFarlan grid): Strategic** — the business cannot operate without IT, and new IT (marketplace, mobile app) drives future growth.

## 2. Organisation (2 levels)
- Board → Audit & Risk Committee
- CEO → CFO, COO, CMO, CIO, CISO
- CIO → IT Infrastructure Manager, Application Manager
- CISO → Security Analyst (1); dotted-line reporting to the Audit & Risk Committee (quarterly)
- Data Protection Officer (DPO): Legal Manager under the CFO, appointed under the PDPA

**Why the CISO reports to the CEO, not the CIO:** the CIO is measured on delivering IT quickly and cheaply, while the CISO must challenge IT risks, so placing the CISO under the CIO creates a conflict of interest (segregation of duties, ISO/IEC 27002:2022 control 5.3). A breach of ~200,000 customer records is a business risk with PDPA administrative fines of up to 5 MTHB, so only the CEO and board can set risk appetite and accept such risk (ISO/IEC 27001:2022 clause 5, Leadership). The dotted line to the Audit & Risk Committee gives the CISO an independent escalation path.

## 3. IT function
| Role | Reports to | Count | Main duties | Key qualifications |
|---|---|---|---|---|
| CIO | CEO | 1 | IT strategy, budget, vendor management | 10+ yrs IT management |
| IT Infrastructure Manager | CIO | 1 | Servers, network, cloud, backup | Cloud and network certification |
| System/Network Administrator | IT Infra Manager | 3 | Operate servers, AD, firewall, backup | 2+ yrs operations |
| Application Manager | CIO | 1 | ERP, web shop roadmap, vendor change requests | Project management |
| Developer | Application Manager | 4 | ERP customisation, integrations | Secure coding training |
| Help desk | IT Infra Manager | 2 | User support, account requests | Customer service |
| CISO | CEO | 1 | ISMS, risk, policy, incident response lead | CISSP/CISM or CISA |
| Security Analyst | CISO | 1 | Log monitoring, vulnerability scans, access reviews | Security+ or equivalent |

**Hiring and development:** background checks before hiring (ISO 27002 6.1); NDA signed on day one (6.6); security awareness training at onboarding and yearly (6.3); all access removed within 24 hours of leaving (5.18, 6.5).

**Segregation of duties:** developers have no access to production; changes are moved to production by system administrators after approval (8.31, 8.32). Help desk creates accounts only after a manager-approved request.

**Incident handling:** staff report incidents to the help desk → Security Analyst triages → CISO leads the response → DPO decides on PDPC notification within 72 hours if personal data is at risk → CEO informed for High incidents.

**User departments:** Sales & Marketing (web shop content, promotions), Operations (warehouse, delivery app), Finance (ERP accounting, payment reconciliation), HR (HR system).

## 4. Systems
| System | Hosting | Data | Owner | Criticality |
|---|---|---|---|---|
| Web shop + mobile API | Cloud (IaaS), maintained by vendor "WebCo" (fictional) | Customer personal data, orders | Application Manager | High |
| ERP (orders, stock, accounting) | On-premises server room | Orders, stock, financials | CFO / Application Manager | High |
| Customer database | On-premises | Personal data of ~200,000 customers | CMO (data owner) | High |
| Active Directory, file server | On-premises | User accounts, office documents | IT Infra Manager | Medium |
| Delivery app | SaaS from logistics partner | Delivery addresses, phone numbers | COO | Medium |
| Email and collaboration | SaaS | Email, files | IT Infra Manager | Medium |

## 5. Network zones and data flows
| Zone | What is there | Security at this zone |
|---|---|---|
| External (Internet) | Customers, payment gateway, attackers | DDoS protection by cloud provider |
| DMZ | Reverse proxy, Web Application Firewall (WAF) | WAF rules, TLS 1.2/1.3 only |
| Cloud (IaaS) | Web shop, mobile API | Security groups, MFA on cloud console, vendor access via PAM |
| Internal (10.0.0.0/16) | ERP, customer DB, AD, file server | Firewall between zones, EDR, central logging |
| Third parties | Vendor WebCo (remote support), logistics partner API | VPN + MFA, API keys, contract with right-to-audit and SLA |

**Main data flows**
1. Customer → (HTTPS) → WAF → web shop in cloud
2. Web shop → (site-to-site VPN) → ERP and customer DB in internal zone
3. Web shop → (HTTPS API) → payment gateway (no card data stored)
4. ERP → (HTTPS API) → logistics partner (only name, phone, address: data minimisation under PDPA)
5. Vendor WebCo → (VPN + MFA + PAM) → cloud web shop, only for approved change requests

**Vendor (WebCo) controls:** SLA 99.9% uptime and 4-hour response for critical issues; every change needs a change request approved by the Application Manager and the CAB; WebCo accounts are enabled only during the approved change window; contract includes confidentiality, PDPA data processing agreement and right to audit (ISO 27002 5.19–5.22).

![Network diagram](network-diagram.svg)

*Editable source: [network-diagram.drawio](network-diagram.drawio) (open at app.diagrams.net).*
