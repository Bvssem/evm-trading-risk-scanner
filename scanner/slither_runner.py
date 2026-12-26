"""Optional Slither subprocess integration with robust JSON parsing."""
import json
import shutil
import subprocess
from pathlib import Path


def run_slither(contract: str | Path) -> dict:
    executable = shutil.which("slither")
    if not executable:
        return {"available": False, "success": False, "findings": [], "error": "Slither not installed"}
    try:
        result = subprocess.run([executable, str(contract), "--json", "-"], text=True, capture_output=True, timeout=180, check=False)
        raw = result.stdout.strip()
        if not raw:
            # Some Slither versions emit JSON on stderr.
            raw = result.stderr.strip()
        parsed = json.loads(raw) if raw else {}
        detectors = parsed.get("results", {}).get("detectors", [])
        return {"available": True, "success": result.returncode == 0, "findings": detectors,
                "error": None if detectors or result.returncode == 0 else (result.stderr[-2000:] or "No JSON output")}
    except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError) as exc:
        return {"available": True, "success": False, "findings": [], "error": str(exc)}
