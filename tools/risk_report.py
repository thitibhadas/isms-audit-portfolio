"""Summarise the risk register and draw a 5x5 risk heat map (SVG, no extra installs).

Usage:  python tools/risk_report.py 03-risk/risk-register.csv
Output: prints a summary and writes 03-risk/heatmap.svg (show it in README with
        ![Risk heat map](03-risk/heatmap.svg))
"""
import csv
import sys
from pathlib import Path


def level(score: int) -> str:
    if score >= 15:
        return "High"
    if score >= 8:
        return "Medium"
    return "Low"


COLOURS = {"High": "#e4572e", "Medium": "#f3a712", "Low": "#76b041"}


def heatmap_svg(rows) -> str:
    cell, left, top = 90, 110, 40
    width, height = left + 5 * cell + 20, top + 5 * cell + 70
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'font-family="Arial, sans-serif" font-size="13">',
             f'<text x="{width / 2}" y="24" text-anchor="middle" font-size="16" font-weight="bold">'
             f'Risk heat map (Likelihood x Impact)</text>']
    for li in range(1, 6):          # rows: likelihood 5 at top
        for im in range(1, 6):      # columns: impact 1 to 5
            x, y = left + (im - 1) * cell, top + (5 - li) * cell
            ids = [r["ID"] for r in rows if int(r["Likelihood"]) == li and int(r["Impact"]) == im]
            colour = COLOURS[level(li * im)]
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{colour}" '
                         f'fill-opacity="0.35" stroke="#ffffff" stroke-width="2"/>')
            parts.append(f'<text x="{x + 6}" y="{y + 16}" fill="#555" font-size="11">{li * im}</text>')
            for k, rid in enumerate(ids[:4]):
                parts.append(f'<text x="{x + cell / 2}" y="{y + 36 + k * 16}" text-anchor="middle" '
                             f'font-weight="bold">{rid}</text>')
        parts.append(f'<text x="{left - 10}" y="{top + (5 - li) * cell + cell / 2 + 4}" '
                     f'text-anchor="end">{li}</text>')
    for im in range(1, 6):
        parts.append(f'<text x="{left + (im - 1) * cell + cell / 2}" y="{top + 5 * cell + 20}" '
                     f'text-anchor="middle">{im}</text>')
    parts.append(f'<text x="{left + 2.5 * cell}" y="{top + 5 * cell + 45}" text-anchor="middle">Impact</text>')
    parts.append(f'<text x="30" y="{top + 2.5 * cell}" text-anchor="middle" '
                 f'transform="rotate(-90 30 {top + 2.5 * cell})">Likelihood</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def main(path: str) -> None:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for r in rows:
        r["Risk"] = int(r["Likelihood"]) * int(r["Impact"])  # recompute, don't trust the file
        r["Level"] = level(r["Risk"])

    counts = {"High": 0, "Medium": 0, "Low": 0}
    for r in rows:
        counts[r["Level"]] += 1

    print(f"Total risks: {len(rows)}")
    for name, n in counts.items():
        print(f"  {name}: {n}")

    print("\nTop 5 risks:")
    for r in sorted(rows, key=lambda r: r["Risk"], reverse=True)[:5]:
        print(f"  {r['ID']}  {r['Risk']:>2}  {r['Level']:<6}  {r['Threat']}  -> {r['ISO27002_2022']}")

    missing = [r["ID"] for r in rows if not r["New control"].strip() and r["Level"] != "Low"]
    if missing:
        print("\nWARNING: Medium/High risks without a new control:", ", ".join(missing))

    out = Path(path).with_name("heatmap.svg")
    out.write_text(heatmap_svg(rows), encoding="utf-8")
    print(f"\nHeat map written to {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "03-risk/risk-register.csv")
