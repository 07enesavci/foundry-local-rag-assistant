"""
Hafta 3, Egzersiz 2: Embed Et ve Sakla / Week 3, Exercise 2: Embed and Store
=============================================================================
Chunklari embedding modeli ile vektore donustur ve SQLite'a kaydet.
Convert chunks to vectors with embedding model and store in SQLite.

Foundry Local GEREKTIRIR / Requires Foundry Local (qwen3-embedding-0.6b)
Calisma suresi / Runtime: ~30-60 saniye (model yuklemesi dahil)
"""

import json
import os
import sqlite3

# =============================================================================
# ORNEKLER / SAMPLE CHUNKS
# Gercek projede bunlar 01_document_chunker.py ciktisidir.
# In a real project these come from 01_document_chunker.py output.
# =============================================================================

SAMPLE_CHUNKS = [
    {
        "source": "python_intro.txt",
        "chunk_id": 0,
        "content": "Python, Guido van Rossum tarafindan 1991 yilinda olusturulan yuksek seviyeli bir programlama dilidir. Okunabilir sozdizimi ile ogrenmesi kolaydir.",
    },
    {
        "source": "python_intro.txt",
        "chunk_id": 1,
        "content": "Python yorumlamali bir dildir, yani kod satirlari aninda calistirilir. Bu ozellik, hizli prototipleme ve interaktif gelistirme icin idealdir.",
    },
    {
        "source": "rag_overview.txt",
        "chunk_id": 0,
        "content": "RAG (Retrieval-Augmented Generation), dil modellerini dis bilgi kaynaklariyla zenginlestiren bir tasarim desenidir. Modelin egitim verisinde olmayan bilgileri kullanmasini saglar.",
    },
    {
        "source": "rag_overview.txt",
        "chunk_id": 1,
        "content": "RAG'in uc adimi: 1. RETRIEVE: Sorguyla alakali belgeler vektorel arama ile bulunur. 2. AUGMENT: Belgeler prompt'a eklenerek bagiam olusturulur. 3. GENERATE: LLM bu baglami kullanarak cevap uretir.",
    },
    {
        "source": "rag_overview.txt",
        "chunk_id": 2,
        "content": "RAG'in en buyuk avantaji, modelin hallucination uretme riskini azaltmasidir. Model, kendi egitim bilgisinden degil, verilen belgelerden cevap uretir.",
    },
]

DB_PATH = "exercise_kb.db"


# =============================================================================
# ADIM 1: FOUNDRY EMBEDDING CLIENT / EMBEDDING CLIENT SETUP
# =============================================================================

def get_embedding_client():
    """
    Foundry Local baglantisi kur ve embedding modelini yukle.
    Set up Foundry Local connection and load embedding model.
    """
    print("[1] Foundry Local baglaniyor / Connecting to Foundry Local...")
    from foundry_local_sdk import FoundryLocalManager, Configuration

    config = Configuration(app_name="rag-exercise-w3")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    print("[1] Embedding modeli yukleniyor / Loading embedding model: qwen3-embedding-0.6b")
    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download()
    model.load()
    client = model.get_embedding_client()
    print("[1] Model hazir / Model ready")
    return client


# =============================================================================
# ADIM 2: SQLITE VERITABANI OLUSTUR / CREATE SQLITE DATABASE
# =============================================================================

def init_exercise_db(db_path: str) -> sqlite3.Connection:
    """
    Exercise veritabanini olustur (varsa sil, yeniden olustur).
    Create exercise database (delete existing, create fresh).
    """
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"[2] Eski veritabani silindi / Old database deleted: {db_path}")

    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE chunks (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            source    TEXT    NOT NULL,
            chunk_id  INTEGER NOT NULL,
            content   TEXT    NOT NULL,
            embedding TEXT    NOT NULL  -- JSON-encoded float list
        )
    """)
    conn.commit()
    print(f"[2] Yeni veritabani olusturuldu / New database created: {db_path}")
    return conn


# =============================================================================
# ADIM 3: CHUNK -> EMBEDDING -> SQLITE / EMBED AND STORE EACH CHUNK
# =============================================================================

def embed_and_store(emb_client, conn: sqlite3.Connection, chunks: list[dict]) -> None:
    """
    Her chunk icin embedding uret ve veritabanina kaydet.
    Generate embedding for each chunk and insert into database.
    """
    print(f"\n[3] {len(chunks)} chunk isleniyor / Processing {len(chunks)} chunks...")

    for i, chunk in enumerate(chunks):
        # Embedding uret / Generate embedding
        resp = emb_client.generate_embedding(chunk["content"])
        embedding = resp.data[0].embedding

        # SQLite'a kaydet / Insert into SQLite
        conn.execute(
            "INSERT INTO chunks (source, chunk_id, content, embedding) VALUES (?,?,?,?)",
            (chunk["source"], chunk["chunk_id"], chunk["content"], json.dumps(embedding)),
        )

        # Ilerleme / Progress
        dim = len(embedding)
        print(f"  [{i+1}/{len(chunks)}] {chunk['source']} chunk-{chunk['chunk_id']} "
              f"-> {dim} boyutlu vektor / {dim}-dim vector")

    conn.commit()
    print(f"[3] Tamamlandi / Done — {len(chunks)} kayit eklendi / records inserted")


# =============================================================================
# ADIM 4: DOGRULAMA SORGUSU / VERIFICATION QUERY
# =============================================================================

def verify_database(conn: sqlite3.Connection) -> None:
    """Veritabanindaki verileri dogrula. / Verify data in database."""
    print("\n[4] Veritabani dogrulama / Database verification")
    print("-" * 50)

    rows = conn.execute("SELECT id, source, chunk_id, LENGTH(content), LENGTH(embedding) FROM chunks").fetchall()
    print(f"{'ID':<4} {'Kaynak/Source':<22} {'Ch':<4} {'Metin':<8} {'Embed(JSON)'}")
    print("-" * 50)
    for row in rows:
        print(f"{row[0]:<4} {row[1]:<22} {row[2]:<4} {row[3]:<8} {row[4]} bytes")

    total = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    print(f"\nToplam / Total: {total} kayit/records")

    # Orn. embedding boyutunu goster / Show example embedding dimension
    sample_emb = conn.execute("SELECT embedding FROM chunks LIMIT 1").fetchone()
    if sample_emb:
        vec = json.loads(sample_emb[0])
        print(f"Embedding boyutu / Embedding dimension: {len(vec)}")
        print(f"Ilk 5 deger / First 5 values: {[round(v, 4) for v in vec[:5]]}")


def main():
    print("=" * 60)
    print("HAFTA 3 - EGZERSIZ 2: Embed Et ve Sakla / Embed and Store")
    print("=" * 60)

    # 1. Model
    emb_client = get_embedding_client()

    # 2. DB
    conn = init_exercise_db(DB_PATH)

    # 3. Embed + Store
    embed_and_store(emb_client, conn, SAMPLE_CHUNKS)

    # 4. Verify
    verify_database(conn)
    conn.close()

    print("\n" + "=" * 60)
    print(f"Veritabani dosyasi / DB file: {os.path.abspath(DB_PATH)}")
    print("Sonraki egzersiz 03_retrieval_function.py bu DB'yi kullanacak.")
    print("Next exercise 03_retrieval_function.py will use this DB.")
    print("=" * 60)

    # -----------------------------------------------------------------
    # GOREV / TASK
    # -----------------------------------------------------------------
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. EKLE: SAMPLE_CHUNKS listesine kendi yazdığın 2 yeni chunk ekle.
     ADD: Add 2 new chunks of your own writing to SAMPLE_CHUNKS.

  2. INCELE: DB dosyasini SQLite browser ile ac ve kayitlari gor.
     EXPLORE: Open the .db file with DB Browser for SQLite.

  3. DUSUN: Neden embedding metni JSON olarak sakliyoruz?
     THINK: Why do we store the embedding as JSON text?
     (Ipucu/Hint: SQLite native FLOAT[] destegi yoktur / no native FLOAT[] support)

  Referans: src/ingest.py  -> ingest_documents()
            src/database.py -> insert_chunk()
  Sonraki / Next: 03_retrieval_function.py
""")


if __name__ == "__main__":
    main()
