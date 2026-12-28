# CODEXON RootSense AI

## Team
CODE TITANS

## Project Overview
RootSense AI is a Python-based AI-assisted
software incident investigation prototype.

It monitors system resources, detects anomalies,
collects read-only evidence, and uses Gemini AI
to explain possible root causes.

## Technology Stack
- Python
- Streamlit
- psutil
- JSON / JSONL
- Google Gemini API
- unittest

## Features
- Live CPU and RAM monitoring
- Anomaly detection
- Historical memory analysis
- Application log investigation
- Rule-based adaptive tool routing
- Evidence filtering
- Investigation audit trail
- Gemini AI diagnosis
- Streamlit dashboard

## Installation

Create a virtual environment:

python -m venv .venv

Install dependencies:

python -m pip install -r requirements.txt

Configure Gemini API credentials
using environment variables.

## Run Dashboard

python -m streamlit run app.py

## Run Tests

python -m unittest discover -p "test_*.py" -v

## Supported Incidents
- HIGH_RAM
- HIGH_CPU
- DB_CONNECTION_TIMEOUT
- HTTP_429
- SCHEMA_VALIDATION_FAILED

## Safety
Investigation functions are read-only.
No automatic remediation is performed.

## Limitations
- Application incident examples use synthetic logs.
- Adaptive tool selection is rule-based.
- Exact root causes require sufficient evidence.
- Production platform connectors are not yet implemented.

## AI Usage
Google Gemini is used for evidence-based
incident analysis and explanation.
## Level 2: Remediation Recommendation and Human Approval

CODEXON RootSense AI Level 2 extends the existing incident investigation system with remediation recommendations and human approval workflows.

### Features

- Incident-specific remediation recommendations
- Risk and impact assessment
- Validation and rollback planning
- Evidence-backed approval package generation
- Human approval, rejection and change requests
- Confidence-aware safety checks
- JSON approval package export
- Streamlit Level 2 dashboard

### Level 2 Workflow

1. Detect and investigate an incident.
2. Analyze evidence using Gemini AI.
3. Generate a remediation recommendation.
4. Assess risks and expected impact.
5. Prepare validation and rollback plans.
6. Generate a human approval package.
7. Request additional evidence when diagnosis confidence is insufficient.
8. Record the human review decision.

### Running Level 2

Run the dashboard using Streamlit with the `level2_dashboard.py` file.

Run the complete investigation and recommendation workflow using `full_workflow.py`.

### Testing

The project successfully passed **33 automated tests** in the development environment.

### Safety

- No automatic remediation is executed.
- Human review is mandatory.
- Insufficient evidence blocks approval.
- Approval does not trigger system changes.

### Limitations

- Remediation recommendations are rule-based.
- Risk assessments are preliminary.
- Confidence checks currently use text matching.
- Production data-platform connectors are not yet implemented.
- Human review decisions are not persisted across sessions.
