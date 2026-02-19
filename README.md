## ETL Python + Airflow + PostgreSQL

ETL на Python, Airflow и PostgreSQL с разделением на тестовую (`test`) и продуктивную (`master`) ветки и CI на GitHub Actions

### 1. Архитектура

- **Источники данных** таблицы в схеме `src` базы PostgreSQL
- **Хранилище данных** таблицы в схеме `dwh` той же базы PostgreSQL
- **ETL** Python (pandas + SQLAlchemy) + Airflow DAG `etl_daily`

Пайплайн:

1. **Extract** чтение таблиц `src.customers`, `src.products`, `src.orders`, `src.order_items`, `src.payments`
2. **Transform** объединение таблиц, расчёт метрик заказов
3. **Load** загрузка в `dwh.dim_customers`, `dwh.dim_products`, `dwh.fact_orders` (для теста используется схема `dwh_test`)

### 2. Подготовка окружения 

1. Установить **PostgreSQL** и создать БД, пользователя и пароль.
2. Установить **Airflow** (через `pip` или `docker-compose`).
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

### 3. Запуск ETL в Airflow

1. Содержимое папки `dags/` поместить в директорию `dags` экземпляра Airflow
2. Проверить, что заданы переменные окружения через `.env` файлы (`DATABASE_URL`, `SRC_SCHEMA`, `DWH_SCHEMA`)

(Важно!) Airflow должен видеть пакет `etl_project`, проще всего запускать Airflow из корня репозитория с `PYTHONPATH` на корень проекта:

```bash
export PYTHONPATH=/path/to/repo
airflow standalone
```

Либо скопировать `etl_project/` рядом с DAGом
3. В Airflow Web UI:
   - Для тест среды запустить DAG `etl_daily` с переменной или переменной окружения `ENV=test`
   - Для прод среды укажите `ENV=prod`

При ручном запуске DAG можно передать конфиг запуска:

```json
{"env": "test"}
```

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

### 6. Проверка результата

```sql
SELECT COUNT(*) FROM dwh_test.fact_orders;
SELECT COUNT(*) FROM dwh.fact_orders;
```

### 7. Git-процесс

- Разработка и тестирование ведутся в ветке `test`
- После завершения работы и прохождения тестов открывается PR из `test` в `master`
- После ревью и merge код из `master` используется для запуска ETL в прод среде

