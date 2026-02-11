from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterable

import psycopg2
from psycopg2.extras import RealDictCursor

from library.config import settings


class Database:
    def __init__(self) -> None:
        self.connection_params = {
            "dbname": settings.db_name,
            "user": settings.db_user,
            "password": settings.db_password,
            "host": settings.db_host,
            "port": settings.db_port,
        }

    @contextmanager
    def get_connection(self):
        conn = psycopg2.connect(**self.connection_params)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def execute(self, query: str, params: Iterable[Any] | None = None) -> None:
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, params)

    def fetch_all(self, query: str, params: Iterable[Any] | None = None) -> list[dict[str, Any]]:
        with self.get_connection() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                return list(cur.fetchall())

    def fetch_one(self, query: str, params: Iterable[Any] | None = None) -> dict[str, Any] | None:
        with self.get_connection() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                row = cur.fetchone()
                return dict(row) if row else None

    def initialize_schema(self, schema_path: str = "sql/schema.sql") -> None:
        sql = Path(schema_path).read_text(encoding="utf-8")
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
