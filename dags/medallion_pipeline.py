from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT_DIR = "/opt/airflow/project"

with DAG(
    dag_id="medallion_pipeline",
    start_date=datetime(2026, 4, 16),
    schedule="*/5 * * * *",
    catchup=False,
    tags=["kafka", "medallion", "analytics"],
) as dag:
    check_bronze = BashOperator(
        task_id="check_bronze",
        bash_command=f"test -f {PROJECT_DIR}/data/bronze/bronze_orders.parquet",
    )

    run_silver = BashOperator(
        task_id="run_silver",
        bash_command=f"cd {PROJECT_DIR} && python -m app.jobs.build_silver_layer",
    )

    run_gold = BashOperator(
        task_id="run_gold",
        bash_command=f"cd {PROJECT_DIR} && python -m app.jobs.build_gold_layer",
    )

    validate_outputs = BashOperator(
        task_id="validate_outputs",
        bash_command=f"cd {PROJECT_DIR} && python -m app.checks.validate_medallion_layers",
    )

    check_bronze >> run_silver >> run_gold >> validate_outputs
