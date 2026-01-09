# IBM AI Enterprise Workflow Capstone

## Overview
This project implements an end-to-end AI enterprise workflow for revenue forecasting
at AAVAIL, covering data ingestion, modeling, deployment, testing, and monitoring.

## Project Structure
- `src/` – Core application and pipeline code
- `models/` – Trained models and metrics
- `logs/` – Prediction logs
- `tests/` – Unit tests
- `reports/` – Written analysis for Parts 1–3

## Running the Project
```bash
pip install -r requirements.txt
pytest aiworkflowcapstonerose/tests -v
python -m aiworkflowcapstonerose.src.app

