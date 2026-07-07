import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "knowledge_base.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                content TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
        """)
        conn.commit()


def insert_chunk(source: str, chunk_index: int, content: str, embedding: list[float]):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO documents (source, chunk_index, content, embedding) VALUES (?, ?, ?, ?)",
            (source, chunk_index, content, json.dumps(embedding))
        )
        conn.commit()


def get_all_chunks() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, source, chunk_index, content, embedding FROM documents"
        ).fetchall()
    return [
        {
            "id": r[0],
            "source": r[1],
            "chunk_index": r[2],
            "content": r[3],
            "embedding": json.loads(r[4])
        }
        for r in rows
    ]


def clear_db():
    with get_connection() as conn:
        conn.execute("DELETE FROM documents")
        conn.commit()


def chunk_count() -> int:
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
