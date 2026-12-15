# Baseline Check Results

Run date: 2026-12-15 · Criteria: SBL01 Security Baseline

| Host | Rule | Area | ISO 27002:2022 | Result | Evidence |
|---|---|---|---|---|---|
| erp-server-01 | BL-01 | Passwords | 5.17 | PASS | meets NIST SP 800-63B-4 |
| erp-server-01 | BL-02 | Admin MFA | 8.5 | PASS | 4 of 4 admins have MFA |
| erp-server-01 | BL-03 | TLS versions | 8.24 | PASS | TLS 1.2/1.3 only |
| erp-server-01 | BL-04 | Certificate validity | 8.24 | PASS | validity 181 days, auto-renew on |
| erp-server-01 | BL-05 | Patching | 8.8 | PASS | oldest missing critical patch 0 days, high 12 days |
| erp-server-01 | BL-06 | Logging | 8.15 | PASS | retention 120 days, central log yes |
| erp-server-01 | BL-07 | Unused services | 8.9 | PASS | only approved services running |
| web-server-01 | BL-01 | Passwords | 5.17 | FAIL | min length 8 < 15; forced change every 90 days; no breached-password blocklist |
| web-server-01 | BL-02 | Admin MFA | 8.5 | FAIL | 3 of 10 admins have MFA |
| web-server-01 | BL-03 | TLS versions | 8.24 | FAIL | weak versions enabled: TLS1.0 |
| web-server-01 | BL-04 | Certificate validity | 8.24 | FAIL | validity 379 days, auto-renew off |
| web-server-01 | BL-05 | Patching | 8.8 | FAIL | oldest missing critical patch 21 days, high 10 days |
| web-server-01 | BL-06 | Logging | 8.15 | FAIL | retention 30 days, central log yes |
| web-server-01 | BL-07 | Unused services | 8.9 | FAIL | unapproved services running: telnet, ftp |

**Compliance: 7/14 checks passed (50%)**
