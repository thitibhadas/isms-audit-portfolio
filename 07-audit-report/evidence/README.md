# Audit evidence samples (synthetic)

SiamFresh Market is a fictional company. The two files here are **synthetic data created by the author** to support findings F3 and F7 in [is-audit-report.md](../is-audit-report.md). They are not extracts from any real system, and the results were designed into the scenario, not discovered.

| File | Rows | Used for | Result |
|---|---|---|---|
| `change-sample.csv` | 25 production changes | F3 Vendor changes made without approval | 9 changes by vendor WebCo with no change request (36%) |
| `leaver-sample.csv` | 20 leavers | F7 Leaver access not removed on time | 4 accounts disabled 3, 6, 9 and 15 days after leaving (20%) |

The audit report states the population sizes (112 changes, 31 leavers) for sampling practice only; the full populations are not included.
