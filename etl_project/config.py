import os
from dataclasses import dataclass

from dotenv import load_dotenv


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(env: str | None = None) -> None:
    """
    Загружает .env-файл в зависимости от окружения (test/prod).
    """
    if env is None:
        env = os.getenv("ENV", "test")
    env_file = os.path.join(BASE_DIR, "config", f".env.{env}")
    if os.path.exists(env_file):
        load_dotenv(env_file, override=False)


@dataclass
class Settings:
    env: str
    db_url: str
    src_schema: str
    dwh_schema: str


def get_settings(env: str | None = None) -> Settings:
    load_env(env)
    if env is None:
        env = os.getenv("ENV", "test")

    db_url = os.getenv("DATABASE_URL", "")
    if not db_url:
        raise RuntimeError("Не задана переменная окружения DATABASE_URL")

    src_schema = os.getenv("SRC_SCHEMA", "src")
    dwh_schema = os.getenv("DWH_SCHEMA", "dwh")

    return Settings(
        env=env,
        db_url=db_url,
        src_schema=src_schema,
        dwh_schema=dwh_schema,
    )

