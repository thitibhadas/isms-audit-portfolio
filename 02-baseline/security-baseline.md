# Security Baseline (SBL01) — SiamFresh Market (fictional)

| Item | Value |
|---|---|
| Document ID | SBL01 |
| Version | 1.0 |
| Owner | CISO (content), IT Infrastructure Manager (implementation) |
| Parent policy | [P1.0 Information Security Policy](../01-policy/information-security-policy.md) |
| Applies to | All production servers, cloud workloads, network devices and laptops |
| Review | Every year, or when a referenced standard changes |

The policy says *what* must be protected; this baseline says *how systems must be configured*. Every requirement is measurable so an auditor can test it, and BL-01 to BL-07 are tested automatically by [`tools/baseline_check.py`](../tools/baseline_check.py). Values are as of December 2026.

| ID | Area | Requirement | Reference | How to verify |
|---|---|---|---|---|
| BL-01 | Passwords | Min. 15 characters if password-only; min. 8 with MFA; allow ≥64; no forced periodic change; check against a breached-password blocklist | NIST SP 800-63B-4; 27002 5.17 | Review AD password policy |
| BL-02 | MFA | MFA for all remote access, admin accounts and cloud consoles | 27002 8.5 | Sample 10 admin accounts |
| BL-03 | TLS | TLS 1.2 or 1.3 only; SSL and TLS 1.0/1.1 disabled | 27002 8.24 | TLS scan of web shop |
| BL-04 | Certificates | Public TLS certificate validity ≤ 200 days (CA/B Forum, from 15 Mar 2026); auto-renew | 27002 8.24 | Check certificate dates |
| BL-05 | Patching | Critical patches within 14 days, high within 30 days | 27002 8.8 | Vulnerability scan report |
| BL-06 | Logging | Security logs kept ≥ 90 days (Computer Crime Act traffic data) and sent to central log | 27002 8.15 | Check SIEM retention |
| BL-07 | Services | Disable unused services and default accounts | 27002 8.9 | Automated (`baseline_check.py`) |
| BL-08 | Backup | Daily backup, one copy offline/immutable, restore test quarterly | 27002 8.13 | Restore test record |
| BL-09 | Wireless | WPA3 (or WPA2-AES) + 802.1X; guest Wi-Fi separated | 27002 8.20 | Wi-Fi config review |
| BL-10 | Endpoint | EDR on all laptops and servers; disk encryption on laptops | 27002 8.1, 8.7 | EDR console |
| BL-11 | Payment pages | Card entry uses the gateway-hosted page; every script on checkout pages is inventoried, justified, allowed by CSP and checked by SRI; tamper detection at least weekly | 27002 8.26, 8.28; PCI DSS v4.0.1 req. 6.4.3 and 11.6.1 | Review script inventory and CSP header; check tamper-alert records |

## Exceptions
A system that cannot meet a requirement needs an approved exception under section 6 of P1.0: a compensating control, CISO approval and an expiry date (maximum 6 months).

## Changes from the original sample template
- Removed 90-day password expiry (NIST SP 800-63B-4 no longer recommends it).
- Certificate validity changed from 379 days to ≤ 200 days.
- GDPR references replaced with PDPA where relevant.
