from __future__ import annotations

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

from etl_project.etl_pipeline import run_etl_once


default_args = {
    "owner": "etl_demo",
    "depends_on_past": False,
    "retries": 0,
}


def _run_etl_for_env(**context) -> None:
    env = context["dag_run"].conf.get("env") or context["params"].get("env") or "test"
    run_etl_once(env=env)


with DAG(
    dag_id="etl_daily",
    default_args=default_args,
    schedule_interval=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["etl", "demo"],
) as dag:
    run_etl_task = PythonOperator(
        task_id="run_etl",
        python_callable=_run_etl_for_env,
        provide_context=True,
    )

