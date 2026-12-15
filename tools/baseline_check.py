"""Check sample system configurations against the SiamFresh security baseline (SBL01).

This is "controls as tests": each baseline rule becomes a small function that returns
PASS or FAIL with evidence. It reads JSON files you created yourself; it does NOT scan
real systems (never scan systems you are not authorised to test).

Usage:  python tools/baseline_check.py 02-baseline/sample-configs
Output: prints results and writes 07-audit-report/baseline-check-results.md
"""
import json
import sys
from datetime import date
from pathlib import Path


# ---- one function per baseline rule ------------------------------------------------
def bl01_passwords(c):
    p = c["password_policy"]
    need = 8 if p["mfa_enabled"] else 15
    problems = []
    if p["min_length"] < need:
        problems.append(f"min length {p['min_length']} < {need}")
    if p["max_length"] < 64:
        problems.append(f"max length {p['max_length']} < 64")
    if p["max_age_days"] > 0:
        problems.append(f"forced change every {p['max_age_days']} days")
    if not p["blocklist_check"]:
        problems.append("no breached-password blocklist")
    return not problems, "; ".join(problems) or "meets NIST SP 800-63B-4"


def bl02_admin_mfa(c):
    m = c["admin_mfa"]
    ok = m["admins_with_mfa"] == m["admins_total"]
    return ok, f"{m['admins_with_mfa']} of {m['admins_total']} admins have MFA"


def bl03_tls(c):
    bad = [v for v in c["tls"]["enabled_versions"] if v not in ("TLS1.2", "TLS1.3")]
    return not bad, f"weak versions enabled: {', '.join(bad)}" if bad else "TLS 1.2/1.3 only"


def bl04_certificate(c):
    cert = c["certificate"]
    days = (date.fromisoformat(cert["not_after"]) - date.fromisoformat(cert["not_before"])).days
    ok = days <= 200 and cert["auto_renew"]
    return ok, f"validity {days} days, auto-renew {'on' if cert['auto_renew'] else 'off'}"


def bl05_patching(c):
    p = c["patching"]
    ok = p["critical_missing_older_than_days"] <= 14 and p["high_missing_older_than_days"] <= 30
    return ok, (f"oldest missing critical patch {p['critical_missing_older_than_days']} days, "
                f"high {p['high_missing_older_than_days']} days")


def bl06_logging(c):
    lg = c["logging"]
    ok = lg["retention_days"] >= 90 and lg["central_log"]
    return ok, f"retention {lg['retention_days']} days, central log {'yes' if lg['central_log'] else 'no'}"


def bl07_services(c):
    s = c["services"]
    bad = [x for x in s["running"] if x not in s["approved"]]
    if bad:
        return False, f"unapproved services running: {', '.join(bad)}"
    return True, "only approved services running"


RULES = [
    ("BL-01", "Passwords", "5.17", bl01_passwords),
    ("BL-02", "Admin MFA", "8.5", bl02_admin_mfa),
    ("BL-03", "TLS versions", "8.24", bl03_tls),
    ("BL-04", "Certificate validity", "8.24", bl04_certificate),
    ("BL-05", "Patching", "8.8", bl05_patching),
    ("BL-06", "Logging", "8.15", bl06_logging),
    ("BL-07", "Unused services", "8.9", bl07_services),
]


def main(folder: str) -> None:
    lines = ["# Baseline Check Results", "",
             f"Run date: {date.today().isoformat()} · Criteria: SBL01 Security Baseline", "",
             "| Host | Rule | Area | ISO 27002:2022 | Result | Evidence |",
             "|---|---|---|---|---|---|"]
    passed = total = 0
    for path in sorted(Path(folder).glob("*.json")):
        config = json.loads(path.read_text(encoding="utf-8"))
        for rule_id, area, iso, check in RULES:
            ok, evidence = check(config)
            total += 1
            passed += ok
            result = "PASS" if ok else "FAIL"
            print(f"{config['hostname']:<15} {rule_id}  {result}  {evidence}")
            lines.append(f"| {config['hostname']} | {rule_id} | {area} | {iso} | {result} | {evidence} |")

    score = round(100 * passed / total) if total else 0
    summary = f"Compliance: {passed}/{total} checks passed ({score}%)"
    print("\n" + summary)
    lines += ["", f"**{summary}**", ""]
    out = Path("07-audit-report/baseline-check-results.md")
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report written to {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "02-baseline/sample-configs")
