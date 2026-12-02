# Unified API POS Data Transformation

## Project Overview
This project integrates REST JSON inventory data and SOAP XML
order data into a unified SQLite database using Python.

## Features
- REST API data extraction
- SOAP API data extraction
- Data transformation and standardization
- SQLite database storage
- Duplicate payload prevention
- Automated ETL scheduling every 5 minutes

## Installation
pip install -r requirements.txt

## Start the API
python -m flask --app main run --host 127.0.0.1 --port 5050

## Run the ETL Pipeline
python -c "from etl_core import run_etl; run_etl()"

## Run the Scheduler
python scheduler.py

## Results
The pipeline successfully retrieved 100 inventory items
and 100 orders per tested execution. Database verification
confirmed storage from both sources and zero duplicate
payload hashes at the time of testing.
