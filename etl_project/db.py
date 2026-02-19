from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .config import Settings


def create_db_engine(settings: Settings) -> Engine:
    """
    создание SQLAlchemy engine для подключения PostgreSQL
    """
    return create_engine(settings.db_url, future=True)


def execute_sql(engine: Engine, sql: str) -> None:
    """
    выполение произвольного SQL без возврата результата
    """
    with engine.begin() as conn:
        conn.execute(text(sql))

