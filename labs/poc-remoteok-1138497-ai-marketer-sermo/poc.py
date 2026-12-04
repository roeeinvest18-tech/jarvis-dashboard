#!/usr/bin/env python3
"""Runnable AI Workflow Triage & Structured Extraction PoC."""
import json
import sys
from pathlib import Path


def process_pipeline(payload: dict) -> dict:
    routed = []
    for item in payload.get("items", []):
        txt = str(item.get("text") or "").lower()
        val = int(item.get("value_usd") or 0)
        if "unsubscribe" in txt:
            queue = "auto_archive"
            priority = "LOW"
        elif val >= 3000 or "urgent" in txt:
            queue = "priority_sales_slack"
            priority = "HIGH"
        else:
            queue = "engineering_support"
            priority = "MEDIUM"
        routed.append({
            "id": item.get("id"),
            "priority": priority,
            "route_to": queue,
            "estimated_value_usd": val,
        })
    return {
        "ingested": len(payload.get("items", [])),
        "actionable_count": sum(1 for r in routed if r["priority"] != "LOW"),
        "routed_items": routed,
    }


def main() -> int:
    sample_path = Path(__file__).with_name("sample_input.json")
    data = json.loads(sample_path.read_text(encoding="utf-8")) if sample_path.exists() else {"items": []}
    result = process_pipeline(data)
    if "--self-test" in sys.argv:
        assert result["actionable_count"] >= 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
