import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        with conn:  # commits on success, rolls back on error
            yield conn
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
            )
        """)


def add_student(name: str, marks: float) -> dict:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO students (name, marks) VALUES (?, ?)", (name, marks)
        )
        return {"id": cur.lastrowid, "name": name, "marks": marks}


def get_students() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name, marks FROM students ORDER BY id")
        return [dict(row) for row in rows]


def delete_student(student_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        return cur.rowcount > 0
