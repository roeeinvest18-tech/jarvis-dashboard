# Working PoC — SOC Analyst (RFA)

## Overview
- **Track:** `cyber_soc`
- **Target Need:** The client needs a SOC Tier 1 analyst to monitor and analyze security tool outputs for malicious activity.
- **Included Files:**
  - `index.html` + `app.js` + `styles.css` — Interactive browser prototype
  - `poc.py` — Zero-dependency Python reference implementation (verified via `--self-test`)
  - `sample_input.json` / `sample_output.json` — Verified fixture input & output

## Quick Run
```bash
python poc.py --self-test
```

## Tailored Architecture
Deploy a dedicated SOC Tier 1 analyst workflow leveraging SIEM event logs and custom detection rules to triage alerts, filter false positives, and escalate validated threats according to predefined runbooks.
