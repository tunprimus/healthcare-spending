#!/usr/bin/env python3
def get_db_connection(db_path, use_sqlalchemy=True, use_sqlite=False, use_duckdb=False):
    import duckdb
    import sqlite3
    from os.path import expanduser, realpath
    from pathlib import Path
    from sqlalchemy import create_engine

    db_path = Path.expanduser(db_path) or realpath(expanduser(db_path))

    if use_sqlalchemy:
        engine = create_engine(f"sqlite:///{db_path}")
        return engine.connect()
    elif use_sqlite:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        return conn
    elif use_duckdb:
        conn = duckdb.connect(db_path)
        return conn

