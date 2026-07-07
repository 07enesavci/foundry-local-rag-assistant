"""
HAFTA 2 - EGZERSIZ 3: SQLite Sandbox
WEEK 2  - EXERCISE 3: SQLite Sandbox

TR: SQLite veritabani olustur, belge ekle, sorgula.
    Gercek projemizdeki src/database.py'nin yaptigini elle dene.
EN: Create SQLite database, add documents, query them.
    Manually try what src/database.py does in the real project.
"""

import sqlite3
import json
import os
import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ── Test veritabani / Test database ─────────────────────────────────────────
# Gercek DB: knowledge_base.db / Real DB: knowledge_base.db
# Test DB: sandbox.db (guvenli / safe -- silebilirsin / you can delete it)
DB_PATH = os.path.join(os.path.dirname(__file__), "sandbox.db")


def create_table(conn: sqlite3.Connection):
    """
    TR: Dokumanlari saklamak icin tablo olustur.
    EN: Create table to store documents.
    """
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            source    TEXT    NOT NULL,
            chunk_idx INTEGER NOT NULL,
            content   TEXT    NOT NULL,
            embedding TEXT    NOT NULL
        )
    """)
    conn.commit()
    print("  OK Tablo olusturuldu / Table created: documents")


def insert_sample_data(conn: sqlite3.Connection):
    """
    TR: Ornek chunk'lar ekle (gercek embedding yerine kisa vektorler kullan).
    EN: Insert sample chunks (use short vectors instead of real embeddings).
    """
    samples = [
        ("python_basics.txt",   0, "Python is a high-level programming language.", [0.8, 0.2, 0.1]),
        ("python_basics.txt",   1, "Python supports lists, dicts, and functions.",  [0.7, 0.3, 0.1]),
        ("rag_explained.txt",   0, "RAG retrieves documents before generating.",    [0.1, 0.9, 0.2]),
        ("foundry_guide.txt",   0, "Foundry Local runs LLMs completely offline.",   [0.2, 0.1, 0.9]),
    ]
    for source, idx, content, embedding in samples:
        conn.execute(
            "INSERT INTO documents (source, chunk_idx, content, embedding) VALUES (?, ?, ?, ?)",
            (source, idx, content, json.dumps(embedding))
        )
    conn.commit()
    print(f"  OK {len(samples)} satir eklendi / {len(samples)} rows inserted")


def query_examples(conn: sqlite3.Connection):
    """
    TR: Farkli SQL sorgulari dene.
    EN: Try different SQL queries.
    """
    queries = [
        ("TUM SATIRLAR / ALL ROWS",
         "SELECT id, source, content FROM documents"),
        ("SADECE BIR KAYNAK / ONLY ONE SOURCE",
         "SELECT id, source, content FROM documents WHERE source = 'python_basics.txt'"),
        ("ANAHTAR KELIME / KEYWORD SEARCH",
         "SELECT id, content FROM documents WHERE content LIKE '%Python%'"),
        ("SAYIM / COUNT",
         "SELECT COUNT(*) as toplam FROM documents"),
    ]

    for title, sql in queries:
        print(f"\n  [{title}]")
        print(f"  SQL: {sql}")
        rows = conn.execute(sql).fetchall()
        for row in rows:
            print(f"  -> {row}")


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 -- SQLite Sandbox")
    print("=" * 60)

    print(f"\n  DB Yolu / DB Path: {DB_PATH}")

    # Onceki test DB'yi temizle / Clean previous test DB
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    with sqlite3.connect(DB_PATH) as conn:
        print("\n[1/3] Tablo olusturuluyor / Creating table...")
        create_table(conn)

        print("\n[2/3] Veri ekleniyor / Inserting data...")
        insert_sample_data(conn)

        print("\n[3/3] Sorgular calistiriliyor / Running queries...")
        query_examples(conn)

    print(f"\n  OK Veritabani kaydedildi / Database saved: {DB_PATH}")
    print("\nOK SQLite sandbox tamamlandi / SQLite sandbox complete!")

    # ── GOREV / TASK ──────────────────────────────────────────────────────────
    # TR: knowledge_base.db dosyasini ac (projenin ana DB'si) ve
    #     gercek chunk'lari sorgula: SELECT * FROM documents LIMIT 5
    # EN: Open knowledge_base.db (the project's main DB) and
    #     query real chunks: SELECT * FROM documents LIMIT 5
