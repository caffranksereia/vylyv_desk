import psycopg2
from psycopg2.extensions import connection

from src.core.config.settings import settings


def get_connection() -> connection:
    return psycopg2.connect(
        host=settings.db_host,
        dbname=settings.db_name,
        user=settings.db_user,
        password=settings.db_password,
        port=settings.db_port,
    )
