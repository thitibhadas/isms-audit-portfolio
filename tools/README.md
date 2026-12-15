# Tools

Both scripts use only the Python standard library (Python 3.10+). No `pip install` needed.

| Script | What it does | Run from the repo root |
|---|---|---|
| `risk_report.py` | Summarises the risk register, warns about risks with no control, draws `03-risk/heatmap.svg` | `python tools/risk_report.py 03-risk/risk-register.csv` |
| `baseline_check.py` | Tests sample configs against baseline rules BL-01 to BL-07, writes `07-audit-report/baseline-check-results.md` | `python tools/baseline_check.py 02-baseline/sample-configs` |

The sample configs are made up. Do not point these scripts at systems you are not authorised to test.
