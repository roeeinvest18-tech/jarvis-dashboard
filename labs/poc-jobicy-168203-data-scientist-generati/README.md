# Working PoC — Data Scientist (Generative AI) (Lingaro)

## Overview
- **Track:** `ai_automation`
- **Target Need:** The client needs a data scientist to build an end-to-end Talk-To-Data solution powered by LLMs, RAG, and multi-agent workflows.
- **Included Files:**
  - `index.html` + `app.js` + `styles.css` — Interactive browser prototype
  - `poc.py` — Zero-dependency Python reference implementation (verified via `--self-test`)
  - `sample_input.json` / `sample_output.json` — Verified fixture input & output

## Quick Run
```bash
python poc.py --self-test
```

## Tailored Architecture
Built using a modular multi-agent orchestration framework combined with a vector-based RAG pipeline to retrieve contextual enterprise data and execute dynamic queries accurately.
