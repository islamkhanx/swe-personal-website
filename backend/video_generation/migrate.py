"""Install queue and storyboard tables once, before starting web or worker roles."""
import os
from pathlib import Path

import psycopg
from procrastinate.schema import SchemaManager


def migrate(dsn):
    with psycopg.connect(dsn) as conn:
        conn.execute("SELECT pg_advisory_xact_lock(hashtext('pws.procrastinate.schema'))")
        installed = conn.execute("SELECT to_regclass('procrastinate_jobs')").fetchone()[0]
        if installed is None:
            conn.execute(SchemaManager.get_schema())
        conn.execute(Path(__file__).with_name("schema.sql").read_text())


if __name__ == "__main__":
    migrate(os.environ["DATABASE_URL"])
