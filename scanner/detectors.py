"""Heuristic, regex-based source detectors. Findings require manual validation."""
from dataclasses import asdict, dataclass
import re
from typing import Iterable

@dataclass
class Finding:
    detector: str
    severity: str
    title: str
    detail: str
    line: int

PATTERNS = [
    ("blacklist_honeypot", "HIGH", "Blacklist may block token transfers", re.compile(r"\b(?:blacklist(?:ed)?|isBlocked|denylist)\b", re.I)),
    ("unrestricted_mint", "CRITICAL", "Mint function requires access-control review", re.compile(r"function\s+\w*mint\w*\s*\([^)]*\)[^{;]*\{", re.I)),
    ("pause_trading", "HIGH", "Trading pause or transfer gate detected", re.compile(r"\b(?:paused|pauseTrading|tradingEnabled|tradingActive)\b", re.I)),
    ("unbounded_fee", "HIGH", "Fee/tax configuration may be unbounded", re.compile(r"\b\w*(?:fee|tax)\w*\b", re.I)),
]

def detect(source: str) -> list[Finding]:
    """Return unique line-level heuristic findings from Solidity source."""
    findings: list[Finding] = []
    for detector, severity, title, pattern in PATTERNS:
        for match in pattern.finditer(source):
            line = source.count("\n", 0, match.start()) + 1
            context = source.splitlines()[line - 1].strip()[:180]
            findings.append(Finding(detector, severity, title, f"Matched source: `{context}`", line))
    return findings

def as_dicts(findings: Iterable[Finding]) -> list[dict]:
    return [asdict(item) for item in findings]
