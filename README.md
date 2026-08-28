# NetSage AI Project Package

## Contents
- `cases.csv` — 30 structured troubleshooting cases.
- `diagnose_prompt.md` — structured AI diagnosis prompt.
- `rule_checker.py` — deterministic validation checks.
- `app.py` — Streamlit dashboard with human review.
- `review_log.csv` — sample responsible-AI review records.
- `README.md` — setup and usage instructions.

## Run
1. Install Python 3.x.
2. Install dependencies: `pip install streamlit pandas`.
3. Open this folder in a terminal.
4. Run: `streamlit run app.py`

## Workflow
Select a case → inspect evidence → run rule checker → review structured diagnosis → Accept/Edit/Reject → record review → inspect dashboard.

## Important
This package is an educational project implementation. The AI output in this local demo is deterministic/sample logic rather than a live external LLM API call. To connect a live model, replace the diagnosis section with an approved model/API integration while preserving the structured JSON schema and human review gate.

A Cisco Packet Tracer `.pkt` file is not included because `.pkt` must be created and saved by Cisco Packet Tracer itself.
