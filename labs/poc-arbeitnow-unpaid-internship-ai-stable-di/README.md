# Working PoC — Unpaid Internship- AI-Stable diffusion & Generative AI Image generation (IndieKidz GmbH)

## Overview
- **Track:** `ai_automation`
- **Target Need:** The client needs an AI image generation pipeline and LoRA training workflow to maintain style and character consistency for children's book illustrations.
- **Included Files:**
  - `index.html` + `app.js` + `styles.css` — Interactive browser prototype
  - `poc.py` — Zero-dependency Python reference implementation (verified via `--self-test`)
  - `sample_input.json` / `sample_output.json` — Verified fixture input & output

## Quick Run
```bash
python poc.py --self-test
```

## Tailored Architecture
Implemented a modular orchestration layer using LangChain and LangGraph to manage prompt expansion and image generation steps. Integrated Stable Diffusion with custom LoRA training workflows to ensure visual continuity across characters and assets.
