from __future__ import annotations

import argparse

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

from .config import Settings, get_settings
from .db import create_db_engine
from .transformations import build_dimensions_and_facts


def _read_table(engine: Engine, full_table_name: str) -> pd.DataFrame:
    sql = f"SELECT * FROM {full_table_name}"
    return pd.read_sql(sql=text(sql), con=engine)


def _load_table(engine: Engine, full_table_name: str, df: pd.DataFrame) -> None:
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE {full_table_name}"))
        df.to_sql(
            name=full_table_name.split(".")[1],
            schema=full_table_name.split(".")[0],
            con=conn,
            if_exists="append",
            index=False,
        )


def run_etl(settings: Settings) -> None:
    """
    полный цикл ETL для одного окружения
    """
    engine = create_db_engine(settings)

    src_customers = f"{settings.src_schema}.customers"
    src_products = f"{settings.src_schema}.products"
    src_orders = f"{settings.src_schema}.orders"
    src_order_items = f"{settings.src_schema}.order_items"

    dwh_dim_customers = f"{settings.dwh_schema}.dim_customers"
    dwh_dim_products = f"{settings.dwh_schema}.dim_products"
    dwh_fact_orders = f"{settings.dwh_schema}.fact_orders"

    customers = _read_table(engine, src_customers)
    products = _read_table(engine, src_products)
    orders = _read_table(engine, src_orders)
    order_items = _read_table(engine, src_order_items)

    dim_customers, dim_products, fact_orders = build_dimensions_and_facts(
        customers, products, orders, order_items
    )

    _load_table(engine, dwh_dim_customers, dim_customers)
    _load_table(engine, dwh_dim_products, dim_products)
    _load_table(engine, dwh_fact_orders, fact_orders)


def run_etl_once(env: str | None = None) -> None:
    """
    для вызова из тестов и Airflow
    """
    settings = get_settings(env)
    run_etl(settings)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--env",
        default=None,
        help="Окружение test или prod (по дефолту берётся из ENV)",
    )
    args = parser.parse_args()
    run_etl_once(env=args.env)


if __name__ == "__main__":
    main()

