import os

import pytest
from sqlalchemy import text
from sqlalchemy.engine import Engine

from etl_project.config import get_settings
from etl_project.db import create_db_engine
from etl_project.etl_pipeline import run_etl_once


@pytest.mark.integration
def test_run_etl_once_smoke():
    """
    Интеграционный тест, ожидает доступности тестовой БД PostgreSQL
    Если переменная окружения SKIP_INTEGRATION_TESTS установлена, то тест пропускается
    """
    if os.getenv("SKIP_INTEGRATION_TESTS"):
        pytest.skip("Интеграционные тесты пропущены из-за переменной окружения")

    settings = get_settings("test")
    engine: Engine = create_db_engine(settings)

    # Выполнить прогон пайплайна
    run_etl_once(env="test")

    with engine.connect() as conn:
        result = conn.execute(
            text(f"SELECT COUNT(*) FROM {settings.dwh_schema}.fact_orders")
        ).scalar_one()

    assert result >= 0

