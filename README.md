# evm-trading-risk-scanner

A small Python + Foundry demonstration project for spotting common token-risk patterns in Solidity source. It combines transparent regex heuristics, optional Slither output, and optional local OmniRoute-generated narrative. **This is educational triage, not an audit or proof of safety.**

## Requirements

- Python 3.10+
- Foundry (`forge`) for compilation
- Optional: Slither (`slither` on `PATH`)
- Optional: an OmniRoute-compatible service at `http://127.0.0.1:20128`

## Quick start

```sh
forge build
python3 scripts/scan.py contracts/HoneypotToken.sol --no-ai
```

The scanner writes `reports/risk_HoneypotToken.md`. Run any Solidity path:

```sh
python3 scripts/scan.py contracts/LegitToken.sol
```

AI is enabled by default; `--no-ai` avoids the local API call. Optional API auth can be set using `OMNIROUTE_API_KEY` (see `.env.example`; the script does not load dotenv files automatically).

## Examples

- `HoneypotToken.sol`: owner-controlled blacklist gates transfers.
- `MintableRugToken.sol`: deliberately unrestricted mint function.
- `PauseTradingToken.sol`: owner can pause transfers.
- `LegitToken.sol`: simple fixed-supply reference implementation.

Regex matches are source-level clues and can include false positives. Slither may be absent; the scanner will report that and still produce a report. A clean report does not mean a contract is safe. See [architecture](docs/ARCHITECTURE.md) and [detectors](docs/DETECTORS.md).
