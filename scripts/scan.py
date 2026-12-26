#!/usr/bin/env python3
"""Scan a Solidity source file and write a Markdown risk report."""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scanner.detectors import detect, as_dicts
from scanner.slither_runner import run_slither
from scanner.ai_analyzer import analyze


def grade(findings: list[dict], slither: dict) -> str:
    weights = {"CRITICAL": 10, "HIGH": 5, "MEDIUM": 2, "LOW": 1, "INFORMATIONAL": 0}
    score = sum(weights.get(f["severity"], 1) for f in findings)
    score += sum(5 if x.get("impact") == "High" else 2 if x.get("impact") == "Medium" else 1
                 for x in slither.get("findings", []))
    return "A" if score == 0 else "B" if score <= 2 else "C" if score <= 5 else "D" if score <= 10 else "F"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("--no-ai", action="store_true", help="Skip OmniRoute analysis")
    args = parser.parse_args()
    path = args.contract.resolve()
    if not path.is_file():
        parser.error(f"contract does not exist: {path}")
    source = path.read_text(encoding="utf-8")
    findings = as_dicts(detect(source))
    slither = run_slither(path)
    risk_grade = grade(findings, slither)
    ai = None if args.no_ai else analyze(path.name, source, findings, slither)
    report = [f"# Risk report: {path.name}", "", f"**Grade: {risk_grade}**", "",
              "> Heuristic output only; this is not an audit. Validate every finding manually.", "",
              "## Regex detector findings", ""]
    if findings:
        report += [f"- **{f['severity']} — {f['title']}** (`{f['detector']}`, line {f['line']}): {f['detail']}" for f in findings]
    else:
        report.append("No regex signatures matched.")
    report += ["", "## Slither", "", f"Available: {slither['available']}; successful: {slither['success']}"]
    if slither.get("error"):
        report.append(f"\nStatus: {slither['error']}")
    for item in slither.get("findings", []):
        report.append(f"- **{item.get('impact', 'Unknown')}** `{item.get('check', 'unknown')}`: {item.get('description', '').strip()}")
    if ai is not None:
        report += ["", "## AI review", "", ai]
    output = ROOT / "reports" / f"risk_{path.stem}.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Grade {risk_grade}; report written to {output.relative_to(ROOT)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
