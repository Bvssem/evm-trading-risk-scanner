"""Optional OmniRoute report enrichment."""
import json
import os
import urllib.error
import urllib.request

ENDPOINT = "http://127.0.0.1:20128/api/v1/chat/completions"

def analyze(contract_name: str, source: str, findings: list[dict], slither: dict) -> str:
    payload = {"model": "auto/best-coding", "messages": [
        {"role": "system", "content": "You are a cautious smart-contract security reviewer. Explain evidence and uncertainty; do not claim a definitive audit."},
        {"role": "user", "content": f"Review {contract_name}. Provide concise markdown risk report.\nRegex findings: {json.dumps(findings)}\nSlither: {json.dumps(slither)}\nSource:\n```solidity\n{source[:24000]}\n```"}
    ], "temperature": 0.2}
    headers = {"Content-Type": "application/json"}
    token = os.getenv("OMNIROUTE_API_KEY")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            data = json.loads(response.read().decode())
        return data["choices"][0]["message"]["content"]
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as exc:
        return f"AI analysis unavailable: {exc}"
