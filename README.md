# Healthcare Data Pipeline (Local)

## Overview
This project demonstrates a local healthcare data-engineering pipeline built using Python.
It simulates ingestion, processing, validation, logging, and output of healthcare event data.

## Architecture
Input JSON → Reader → Processor → Writer → Output JSON

## Components
- reader.py: Reads input healthcare events
- processor.py: Applies business rules and validation
- writer.py: Writes processed events to output
- main.py: Orchestrates the pipeline

## Business Rules
- Process only abnormal healthcare events
- Handle missing or invalid data safely
- Log all processing decisions

## Tech Stack
- Python
- JSON
- Logging
- Git

## How to Run
```bash
python src/main.py
