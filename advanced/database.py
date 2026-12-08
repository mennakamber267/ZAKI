import os
from contextlib import contextmanager

import psycopg
from psycopg.rows import dict_row


DATABASE_URL = os.environ["DATABASE_URL"]


def connect_db():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row,
        sslmode="require",
        connect_timeout=10
    )


@contextmanager
def database_transaction():
    connection = connect_db()

    try:
        yield connection
        connection.commit()

    except BaseException:
        if not connection.closed:
            try:
                connection.rollback()
            except psycopg.Error:
                pass
        raise

    finally:
        connection.close()
