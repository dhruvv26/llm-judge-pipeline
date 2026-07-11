# LLM-as-Judge Evaluation Pipeline

## Overview

This project implements a structured LLM evaluation pipeline using Gemini as an independent judge.

Features

- Pairwise A/B Judging
- Structured JSON Verdicts
- Robust JSON Parsing
- Position Bias Detection
- Test-Retest Consistency
- Logging
- Token Tracking
- Latency Tracking
- Report Generation
- CSV + JSON Reports
- Visualization

## Folder Structure

judge/
configs/
reports/
logs/
test_suite/

## Run

```bash
pip install -r requirements.txt
```

```bash
python app.py
```

## Outputs

reports/report.json

reports/report.csv

reports/charts.png

logs/judge.log

## Note

The repository includes a larger evaluation suite.

For demonstration, only the first 5 test cases were executed because the free-tier Gemini API limits requests per day.

The pipeline supports running the full evaluation suite when a higher API quota is available.