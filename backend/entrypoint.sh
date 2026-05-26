#!/bin/sh

set -e

echo "Starting PinSight API container..."

echo "Waiting for PostgreSQL to be ready..."

python - <<'PY'
import os
import time
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

database_url = os.environ.get("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL is not set")

engine = create_engine(database_url)

max_attempts = 30

for attempt in range(1, max_attempts + 1):
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("PostgreSQL is ready.")
        break
    except OperationalError:
        print(f"PostgreSQL is not ready yet. Attempt {attempt}/{max_attempts}...")
        time.sleep(2)
else:
    raise RuntimeError("PostgreSQL did not become ready in time")
PY

echo "Running Alembic migrations..."
alembic upgrade head

echo "Starting Uvicorn..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000