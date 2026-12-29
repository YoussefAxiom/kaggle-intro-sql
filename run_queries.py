"""Run the course queries against an in-memory SQLite database.

Each query in queries.sql is separated by a `-- N.` comment. This splits them,
runs each one and prints the rows, so the SQL can be checked without BigQuery.
"""
import pathlib
import sqlite3

HERE = pathlib.Path(__file__).parent


def build_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript((HERE / "schema.sql").read_text())
    return conn


def load_queries() -> list:
    text = (HERE / "queries.sql").read_text()
    blocks, current = [], []
    for line in text.splitlines():
        if line.startswith("-- ") and line[3:4].isdigit() and current:
            blocks.append("\n".join(current).strip())
            current = [line]
        elif line.startswith("-- ") and line[3:4].isdigit():
            current = [line]
        elif line.strip():
            current.append(line)
    if current:
        blocks.append("\n".join(current).strip())
    return [b for b in blocks if b]


def run(query: str) -> tuple:
    conn = build_db()
    cursor = conn.execute(query)
    rows = cursor.fetchall()
    cols = [d[0] for d in cursor.description]
    conn.close()
    return cols, rows


if __name__ == "__main__":
    for i, query in enumerate(load_queries(), start=1):
        cols, rows = run(query)
        print(f"\n=== Query {i} ===")
        print(" | ".join(cols))
        for row in rows:
            print(row)
