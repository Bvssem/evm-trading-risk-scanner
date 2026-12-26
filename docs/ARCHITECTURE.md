# Architecture

`contracts/` contains four self-contained Solidity examples compiled by Foundry using solc 0.8.20. The intentionally risky examples are mock teaching artifacts, not production tokens.

`scripts/scan.py` is the CLI orchestration layer. It reads a contract, calls `scanner.detectors.detect`, invokes `scanner.slither_runner.run_slither`, derives a coarse A–F grade, optionally requests an OmniRoute report, then writes `reports/risk_<Name>.md`.

The scanner's core dependencies are Python standard library only. Slither is an optional subprocess integration. AI output is advisory and may be incorrect; source and tool output are sent to the configured local endpoint only when AI is enabled.

## Grade model

Regex severity points: Critical 10, High 5, Medium 2, Low 1. Slither findings add coarse impact-based points. Scores map to A (0), B (1–2), C (3–5), D (6–10), F (>10). This is intentionally simple and should not be used as a financial decision or security certification.
