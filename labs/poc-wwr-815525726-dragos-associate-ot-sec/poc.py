#!/usr/bin/env python3
"""Runnable SOC Detection & Triage PoC (Zero external dependencies)."""
import json
import sys
from pathlib import Path


def triage_events(payload: dict) -> dict:
    alerts = []
    for ev in payload.get("events", []):
        score = 0
        reasons = []
        if int(ev.get("attempts") or 0) >= 10 and ev.get("event_id") == 4625:
            score += 55
            reasons.append("Brute-force threshold exceeded (Event 4625 >= 10)")
        cmd = str(ev.get("cmd") or "").lower()
        if "-enc" in cmd or "encodedcommand" in cmd:
            score += 65
            reasons.append("Suspicious encoded PowerShell execution (MITRE T1059.001)")
        if str(ev.get("user") or "").startswith("svc_") and score > 0:
            score += 20
            reasons.append("Service account lateral/execution anomaly")
        if score >= 50:
            alerts.append({
                "host": ev.get("host", "unknown"),
                "user": ev.get("user", "unknown"),
                "severity": "HIGH" if score >= 75 else "MEDIUM",
                "risk_score": min(100, score),
                "reasons": reasons,
                "recommended_action": "Isolate host session & rotate service credentials",
            })
    return {
        "processed_events": len(payload.get("events", [])),
        "triggered_alerts": len(alerts),
        "alerts": alerts,
    }


def main() -> int:
    sample_path = Path(__file__).with_name("sample_input.json")
    data = json.loads(sample_path.read_text(encoding="utf-8")) if sample_path.exists() else {"events": []}
    result = triage_events(data)
    if "--self-test" in sys.argv:
        assert result["triggered_alerts"] >= 1, "Expected at least one detection alert"
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
