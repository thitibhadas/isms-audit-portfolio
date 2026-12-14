# Company Profile — SiamFresh Market Co., Ltd. (fictional)

## 1. Business
- Founded: 2019, Bangkok. Employees: 180. Revenue: ~600 MTHB/year.
- Products: online grocery orders via web and mobile app, same-day delivery.
- Why security matters: customer personal data (PDPA), online payments via a payment gateway, 24×7 availability.

## 2. Organisation (2 levels)
- CEO → CFO, COO, CMO, CIO
- CIO → IT Infrastructure Manager, Application Manager, CISO (TODO: decide — does the CISO report to the CIO or the CEO? Explain why.)

## 3. IT function
| Role | Count | Duties |
|---|---|---|
| CIO | 1 | IT strategy, budget |
| CISO | 1 | ISMS, risk, incidents |
| Sys/Network admin | 3 | Servers, network, backup |
| Developers | 4 | ERP customisation, integrations |
| Help desk | 2 | User support, account requests |

## 4. Systems and network zones
| Zone | Systems | Notes |
|---|---|---|
| External / Internet | Customers, payment gateway | |
| DMZ | Reverse proxy, WAF | |
| Cloud (IaaS) | Web shop, mobile API | Maintained by vendor "WebCo" (fictional) |
| Internal | ERP, customer DB, file server, AD | 10.0.0.0/16 |
| Third parties | Logistics partner API, vendor remote access | Via VPN + MFA |

TODO: draw the network diagram in draw.io, export as `network-diagram.png` into this folder, and show data flows between zones.
