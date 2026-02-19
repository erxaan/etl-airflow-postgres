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
    dag_run = context.get("dag_run")
    dag_run_conf = getattr(dag_run, "conf", None) if dag_run else None
    params = context.get("params") or {}

    env = (dag_run_conf or {}).get("env") or params.get("env") or "test"
    run_etl_once(env=env)


with DAG(
    dag_id="etl_daily",
    default_args=default_args,
    schedule_interval=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
    params={"env": "test"},
    tags=["etl", "demo"],
) as dag:
    run_etl_task = PythonOperator(
        task_id="run_etl",
        python_callable=_run_etl_for_env,
    )

