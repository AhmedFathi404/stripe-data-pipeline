from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os

default_args = {
    "owner": "ahmed",
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="stripe_data_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 3, 27),
    schedule="@hourly",
    catchup=False,
) as dag:

    t1 = PythonOperator(
        task_id="ingest_customers",
        python_callable=lambda: os.system("python dags/1st_Project/stripe_ingestion.py")
    )

    t2 = PythonOperator(
        task_id="load_to_dw",
        python_callable=lambda: os.system("python dags/1st_Project/load_to_dw.py")
    )

    t3 = PythonOperator(
        task_id="create_summary",
        python_callable=lambda: os.system("python dags/1st_Project/create_summary.py")
    )

    t1 >> t2 >> t3