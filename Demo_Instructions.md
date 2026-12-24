# CODE TITANS | CODEXON RootSense AI
## Demo Instructions (Level 1 Prototype)

### Prerequisites
- Windows with Python and a working internet connection for optional Gemini calls.
- The project source code and a configured Python environment.
- A valid Gemini API credential stored privately in `.env` (never commit this file).
- Synthetic sample application logs clearly identified as demo data.

### Setup
Open PowerShell in the `RootSense-AI` folder.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Configure the Gemini credentials according to `gemini_diagnosis.py`. Do not paste keys into screenshots or documentation. Check the actual environment variable names in your source code.

### Run the dashboard
```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open the **Local URL** printed in the terminal, usually `http://localhost:8501`.

### Demo A: Live CPU and RAM
1. Show the CPU and RAM metrics and updating graph.
2. Explain that `psutil` collects actual local measurements.
3. Click **Run Detection Agent**.
4. If CPU/RAM is below threshold, explain that `NO_INCIDENT` is a valid result. Do not artificially overload the laptop.
5. Click **Run Gemini AI Investigation** only if an incident is detected. This may incur API usage charges.
6. Check process evidence, historical trend and `history_freshness`. Stale history must not be presented as current.

### Demo B: Synthetic application incident
1. Ensure `application_logs.jsonl` contains synthetic example events. If missing, run the local test generator once:

```powershell
.\.venv\Scripts\python.exe generate_test_logs.py
```

2. In **CODEXON - Adaptive AI Investigation**, choose `DB_CONNECTION_TIMEOUT`.
3. Click **Run Adaptive AI Investigation** once.
4. Show selected tool `application_logs`, matching event ID `DEMO-1`, the audit ID, and Gemini's uncertainty-aware report.
5. Repeat with `HTTP_429` (expect `DEMO-2`) and `SCHEMA_VALIDATION_FAILED` (expect `DEMO-3`).
6. Note that repeated generator runs may duplicate event IDs; inspect the logs if counts differ.

### Automated tests
```powershell
.\.venv\Scripts\python.exe -m unittest discover -p "test_*.py" -v
```
Confirm the final line is `OK`; previously 21 tests were reported. A test count alone is not proof that tests passed.

### What to explain to reviewers
- **Detection**: threshold-based abnormal signals.
- **Investigation**: read-only metrics and JSONL log evidence.
- **Adaptive routing**: Python rules select appropriate investigation functions, not autonomous Gemini tool selection.
- **Diagnosis**: Gemini compares possible explanations, confidence and missing evidence.
- **Audit**: a separate local JSONL record captures investigation ID, tools and evidence IDs.
- **Scope**: local live monitoring plus synthetic application incidents. No production platform connector or automated remediation is claimed.

### Troubleshooting
- If port 8501 is occupied, open the URL printed by Streamlit.
- If Gemini fails, check the local network, API quota, configuration and error status without exposing credentials.
- If no incident is detected, use the synthetic application scenario rather than forcing CPU/RAM usage.
- If history is `STALE`, run `history_monitor.py` in a separate terminal to collect fresh observations and stop with Ctrl+C.

### Security and submission
Never upload `.env`, its copies, `.venv`, backup credentials, private system logs or local audit data. Include only explicitly labeled synthetic demo logs. Verify GitHub and presentation share links in a private browser window before submitting.
