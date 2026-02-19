## ETL Python + Airflow + PostgreSQL

ETL на Python, Airflow и PostgreSQL с разделением на тестовую (`test`) и продуктивную (`master`) ветки и CI на GitHub Actions

### 1. Архитектура

- **Источники данных** таблицы в схеме `src` базы PostgreSQL
- **Хранилище данных** таблицы в схеме `dwh` той же базы PostgreSQL
- **ETL** Python (pandas + SQLAlchemy) + Airflow DAG `etl_daily`

Пайплайн:

1. **Extract** чтение таблиц `src.customers`, `src.products`, `src.orders`, `src.order_items`
2. **Transform** объединение таблиц, расчёт метрик заказов
3. **Load** загрузка в `dwh.dim_customers`, `dwh.dim_products`, `dwh.fact_orders`

### 2. Подготовка окружения 

1. Установить **PostgreSQL** и создать БД, пользователя и пароль.
2. Установить **Airflow** (через `pip` или `docker-compose`) и настроить:
   - Airflow Connection для тестовой среды, например `postgres_test`.
   - Airflow Connection для продуктивной среды, например `postgres_prod`.
3. Клонировать репозиторий и установить зависимости:

```bash
pip install -r requirements.txt
```

4. Применить SQL-скрипты к БД:

```bash
psql "$DATABASE_URL" -f sql/init_sources.sql
psql "$DATABASE_URL" -f sql/init_warehouse.sql
```

5. Скопировать и заполнить конфиги:

```bash
cp config/.env.test.example config/.env.test
cp config/.env.prod.example config/.env.prod
```

(Заполнить строки подключения к PostgreSQL и другие переменные)

### 3. Запуск ETL в Airflow

1. Содержимое папки `dags/` поместить в директорию `dags` экземпляра Airflow
2. Проверить Airflow Connections `postgres_test` и `postgres_prod`
3. В Airflow Web UI:
   - Для тест среды запустить DAG `etl_daily` с переменной или переменной окружения `ENV=test`
   - Для прод среды укажите `ENV=prod`

DAG вызывает функции из `etl_project.etl_pipeline`, которые используют настройки из `etl_project.config`

### 4. Локальный запуск ETL без Airflow

```bash
python -m etl_project.etl_pipeline --env test
python -m etl_project.etl_pipeline --env prod
```

### 5. Тесты

Запуск юнит и интеграционных тестов:

```bash
pytest
```

### 6. Git-процесс

- Разработка и тестирование ведутся в ветке `test`
- После завершения работы и прохождения тестов открывается PR из `test` в `master`
- После ревью и merge код из `master` используется для запуска ETL в продуктивной среде

