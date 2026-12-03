import sqlite3

from neuro_grounding.database import connect_database


def test_connect_database_creates_parent_and_returns_rows(tmp_path) -> None:
    database_path = tmp_path / "nested" / "app.sqlite3"

    with connect_database(database_path) as connection:
        connection.execute("CREATE TABLE sample (value TEXT)")
        connection.execute("INSERT INTO sample VALUES (?)", ("ready",))
        row = connection.execute("SELECT value FROM sample").fetchone()

    assert isinstance(row, sqlite3.Row)
    assert row["value"] == "ready"
    assert database_path.exists()
