# AI Usage Declaration

## Project
CODEXON RootSense AI

## Team
CODE TITANS

## AI Provider
Google Gemini

## AI Model
Exact model name/version: To be verified from configuration.

## Purpose of AI
Gemini analyzes collected system metrics and
application logs to produce evidence-based
incident diagnosis reports.

## AI Responsibilities
1. Analyze investigation evidence.
2. Compare possible root causes.
3. Explain supporting evidence.
4. Identify missing information.
5. Describe confidence and uncertainty.
6. Recommend read-only investigation checks.

## Agent Architecture
- Python-based workflow
- Rule-based investigation tool selection
- Gemini-assisted diagnosis
- Read-only evidence collection
- Investigation audit trail

## Safety
The AI does not execute remediation commands.
It cannot restart services, modify databases,
or change investigated system configurations.

## Data Sources
- Live local CPU/RAM measurements
- Historical system metrics
- Synthetic application logs

## External Services
Google Gemini API

## API Usage
Model version: To be verified
Total tokens: To be measured
Total API calls: To be measured
Tool calls: To be measured

## Development Assistance
AI coding assistance was used during development.
The team is responsible for reviewing, understanding,
testing and maintaining the submitted code.

## Limitations
- Application failure examples use synthetic data.
- Exact root causes are not always confirmed.
- Tool selection is currently rule-based.
- Production platform connectors are not implemented.
- ## Level 2 AI Usage

Level 2 uses Python-based rule logic for
remediation recommendations and risk assessment.

Google Gemini supports incident diagnosis.

The system generates human approval packages.

No automatic remediation is executed.

## Level 2 Safety

- Read-only investigation
- Human approval required
- Insufficient evidence blocks approval
- No automatic system changes

## Usage Metrics

Gemini model: Pending verification
Total tokens: Not measured
Total API calls: Not measured
Tool calls: Not measured
