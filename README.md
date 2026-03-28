# Stripe Data Pipeline (Airflow + Docker)



## Overview

This project is an end-to-end Data Engineering pipeline that extracts data from Stripe API, loads it into a Postgres Data Warehouse, and creates analytics tables.



The pipeline is orchestrated using Apache Airflow and runs inside Docker.



-------------------------------------------------------------



## Tech Stack

- Python

- Apache Airflow

- Docker & Docker Compose

- PostgreSQL

- Stripe API



-------------------------------------------------------------



## Pipeline Flow

1. Extract data from Stripe API (Customers, Payments, Invoices)

2. Store raw data as JSON files

3. Load data into Data Warehouse (Postgres)

4. Transform data into analytics table (`customers_summary`)

5. Orchestrate everything using Airflow DAG





--------------------------------------------------



## Project Structure



airflow_project/

│

├── dags/

│ ├── 1st_Project/

│ │ ├── stripe_ingestion.py

│ │ ├── load_to_dw.py

│ │ └── create_summary.py

│ │

│ └── stripe_pipeline.py

│

├── docker-compose.yaml



----------------------------------------------



## How to Run



### 1. Start Docker

docker compose up -d

###2. Open Airflow UI



http://localhost:8080



username: airflow

password: airflow



3. Run Pipeline

Trigger DAG: stripe\_data\_pipeline

------------------------------------------------



Output Tables

dim_customers

fact_payments

fact_invoices

customers_summary



-----------------------------------------------



Notes

DAG runs hourly

Includes retry mechanism

Logs available in Airflow UI



-------------------------------------------------------------------------------------------------------

Author



Ahmed Fathi



Data Engineering Project



