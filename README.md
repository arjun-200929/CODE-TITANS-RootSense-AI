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