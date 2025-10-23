from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.dummy import DummyOperator
from datetime import datetime
from src.data_migration_flow import transform_records, validate_balances, generate_report

default_args = {"owner": "rappi_test", "retries": 0}

with DAG(
    dag_id="data_migration_dag",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
    default_args=default_args,
    description="Data migration flow simulation",
) as dag:

    start = DummyOperator(task_id="start")

    transform = PythonOperator(
        task_id="transform_records",
        python_callable=transform_records,
    )

    validate = PythonOperator(
        task_id="validate_balances",
        python_callable=validate_balances,
    )

    report = PythonOperator(
        task_id="generate_report",
        python_callable=generate_report,
    )

    end = DummyOperator(task_id="end")

    start >> transform >> validate >> report >> end
