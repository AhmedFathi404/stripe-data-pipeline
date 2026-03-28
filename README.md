\# Stripe Data Pipeline (Airflow + Docker)



\## Overview

This project is an end-to-end Data Engineering pipeline that extracts data from Stripe API, loads it into a Postgres Data Warehouse, and creates analytics tables.



The pipeline is orchestrated using Apache Airflow and runs inside Docker.



\-------------------------------------------------------------



\## Tech Stack

\- Python

\- Apache Airflow

\- Docker \& Docker Compose

\- PostgreSQL

\- Stripe API



\-------------------------------------------------------------



\## Pipeline Flow

1\. Extract data from Stripe API (Customers, Payments, Invoices)

2\. Store raw data as JSON files

3\. Load data into Data Warehouse (Postgres)

4\. Transform data into analytics table (`customers\_summary`)

5\. Orchestrate everything using Airflow DAG





\--------------------------------------------------



\## Project Structure



airflow\_project/

│

├── dags/

│ ├── 1st\_Project/

│ │ ├── stripe\_ingestion.py

│ │ ├── load\_to\_dw.py

│ │ └── create\_summary.py

│ │

│ └── stripe\_pipeline.py

│

├── docker-compose.yaml



\----------------------------------------------



\## How to Run



\### 1. Start Docker

docker compose up -d

\###2. Open Airflow UI



http://localhost:8080



username: airflow

password: airflow



3\. Run Pipeline

Trigger DAG: stripe\_data\_pipeline

\------------------------------------------------



Output Tables

dim\_customers

fact\_payments

fact\_invoices

customers\_summary



\-----------------------------------------------



Notes

DAG runs daily

Includes retry mechanism

Logs available in Airflow UI



\-------------------------------------------------------------------------------------------------------

Author



Ahmed Fathi



Data Engineering Project



