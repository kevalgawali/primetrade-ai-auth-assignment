from psycopg2 import pool
from app.core.config import DATABASE_URL

_pool: pool.ThreadedConnectionPool | None = None


def init_pool(minconn: int = 2, maxconn: int = 10):
    global _pool
    _pool = pool.ThreadedConnectionPool(minconn, maxconn, DATABASE_URL)


def get_conn():
    if _pool is None:
        raise RuntimeError("Database pool not initialised. Call init_pool() first.")
    return _pool.getconn()


def put_conn(conn):
    if _pool is not None:
        _pool.putconn(conn)


def close_pool():
    if _pool is not None:
        _pool.closeall()
