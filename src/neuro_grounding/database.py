"""SQLite connection setup."""

import sqlite3
from pathlib import Path


def connect_database(path: str | Path) -> sqlite3.Connection:
    """Open a SQLite database, creating its parent directory when needed."""
    database_path = Path(path)
    if database_path != Path(":memory:"):
        database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection
