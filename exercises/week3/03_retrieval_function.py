"""
Hafta 3, Egzersiz 3: Retrieval Fonksiyonu / Week 3, Exercise 3: Retrieval Function
====================================================================================
Bir sorgu icin en alakali chunk'lari bul — cosine similarity ile.
Find the most relevant chunks for a query — using cosine similarity.

Onkosul / Prerequisite: 02_embed_and_store.py calistirilmis olmali
                        02_embed_and_store.py must have been run first

Foundry Local GEREKTIRIR / Requires Foundry Local (qwen3-embedding-0.6b)
"""

import json
import math
import os
import sqlite3

DB_PATH = "exercise_kb.db"

# =============================================================================
# ADIM 1: TUM CHUNK'LARI YUKLE / LOAD ALL CHUNKS FROM DB
# =============================================================================

def load_all_chunks(db_path: str) -> list[dict]:
    """
    SQLite'tan tum chunk'lari ve embedding'lerini yukle.
    Load all chunks and their embeddings from SQLite.
    """
    if not os.path.exists(db_path):
        raise FileNotFoundError(
            f"Veritabani bulunamadi: {db_path}\n"
            f"Lutce once 02_embed_and_store.py calistirin.\n"
            f"Database not found. Please run 02_embed_and_store.py first."
        )

    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT id, source, chunk_id, content, embedding FROM chunks").fetchall()
    conn.close()

    chunks = []
    for row in rows:
        chunks.append({
            "id": row[0],
            "source": row[1],
            "chunk_id": row[2],
            "content": row[3],
            "embedding": json.loads(row[4]),  # JSON -> float list
        })

    print(f"[DB] {len(chunks)} chunk yuklendi / loaded from {db_path}")
    return chunks


# =============================================================================
# ADIM 2: COSINE SIMILARITY (EL ILE / MANUAL — numpy yok)
# =============================================================================

def dot_product(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def magnitude(v: list[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """
    cos(theta) = (A . B) / (|A| * |B|)

    Manuel uygulama — numpy olmadan.
    Manual implementation — without numpy.
    """
    dot = dot_product(a, b)
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


# =============================================================================
# ADIM 3: RETRIEVAL FONKSIYONU / RETRIEVAL FUNCTION
# =============================================================================

def find_top_chunks(query_embedding: list[float], chunks: list[dict], top_k: int = 3) -> list[dict]:
    """
    Sorgu vektoru ile her chunk'i karsilastir, en benzer top_k'yi dondur.
    Compare query vector with every chunk, return top_k most similar.
    """
    scored = []
    for chunk in chunks:
        score = cosine_similarity(query_embedding, chunk["embedding"])
        scored.append({**chunk, "score": score})

    # Yuksekten dusuge sirala / Sort descending
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]


def embed_query(emb_client, query: str) -> list[float]:
    """Sorguyu vektore donustur. / Convert query to vector."""
    resp = emb_client.generate_embedding(query)
    return resp.data[0].embedding


# =============================================================================
# ADIM 4: SKOR GORSELLESRME / SCORE VISUALIZATION
# =============================================================================

def score_bar(score: float, width: int = 20) -> str:
    filled = int(score * width)
    return "[" + "#" * filled + "." * (width - filled) + "]"


def print_results(query: str, results: list[dict]) -> None:
    print(f"\n  Sorgu / Query : '{query}'")
    print(f"  {'Skor':<8} {'Gorsel':<24} {'Kaynak':<22} {'Metin (ilk 60)'}")
    print("  " + "-" * 90)
    for r in results:
        bar = score_bar(r["score"])
        preview = r["content"][:60].replace("\n", " ")
        print(f"  {r['score']:.4f}  {bar}  {r['source']:<22} {preview}...")


# =============================================================================
# ANA PROGRAM / MAIN
# =============================================================================

def get_embedding_client():
    print("[Foundry] Embedding modeli yukleniyor / Loading embedding model...")
    from foundry_local_sdk import FoundryLocalManager, Configuration
    config = Configuration(app_name="rag-exercise-w3-retrieval")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model("qwen3-embedding-0.6b")
    model.download()
    model.load()
    print("[Foundry] Hazir / Ready")
    return model.get_embedding_client()


def main():
    print("=" * 60)
    print("HAFTA 3 - EGZERSIZ 3: Retrieval Fonksiyonu")
    print("             Week 3 - Exercise 3: Retrieval Function")
    print("=" * 60)

    # 1. DB'den chunk'lari yukle
    all_chunks = load_all_chunks(DB_PATH)

    # 2. Foundry embedding client
    emb_client = get_embedding_client()

    # 3. Test sorguları / Test queries
    TEST_QUERIES = [
        "Python nasil calisir?",
        "RAG nedir ve neden kullanilir?",
        "Hallucination problemi nasil cozulur?",
        "Python ile prototip yapabilir miyim?",
    ]

    print("\n" + "=" * 60)
    print("TEST SORGULARI / TEST QUERIES")
    print("=" * 60)

    for query in TEST_QUERIES:
        query_vec = embed_query(emb_client, query)
        results = find_top_chunks(query_vec, all_chunks, top_k=3)
        print_results(query, results)

    # 4. Karsilastirma: manual vs numpy
    print("\n" + "=" * 60)
    print("KARSILASTIRMA: Manuel vs NumPy / Comparison: Manual vs NumPy")
    print("=" * 60)
    try:
        import numpy as np
        a = all_chunks[0]["embedding"]
        b = all_chunks[1]["embedding"]
        manual = cosine_similarity(a, b)
        numpy_val = float(
            np.dot(np.array(a), np.array(b)) /
            (np.linalg.norm(a) * np.linalg.norm(b))
        )
        diff = abs(manual - numpy_val)
        print(f"  Manuel sonuc  / Manual result : {manual:.8f}")
        print(f"  NumPy sonucu  / NumPy result  : {numpy_val:.8f}")
        print(f"  Fark / Diff   : {diff:.10f}  {'AYNI / SAME' if diff < 1e-6 else 'FARKLI!'}")
    except ImportError:
        print("  NumPy yuklu degil / NumPy not installed — manual only")

    print("\n" + "=" * 60)
    print("Referans uygulama / Reference implementation:")
    print("  src/retrieval.py -> find_relevant_chunks()")
    print("  (NumPy kullanir, bizim gibi cosine yapar / uses NumPy, same cosine)")
    print("=" * 60)

    # -----------------------------------------------------------------
    # GOREV / TASK
    # -----------------------------------------------------------------
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. DENE: top_k=1 ve top_k=5 ile find_top_chunks cagir ve karsilastir.
     TRY: Call find_top_chunks with top_k=1 and top_k=5, compare.

  2. EKLE: TEST_QUERIES listesine kendi sorunu yaz ve sonucu incele.
     ADD: Write your own query in TEST_QUERIES and examine results.

  3. DUSUN: En dusuk skorlu chunk hangi sorguda geldi? Neden?
     THINK: Which query got the lowest score? Why?

  4. CEVAPLA: Neden her sorgu icin tum DB'yi taramak zorundayiz?
     ANSWER: Why must we scan the whole DB for every query?
     (Ipucu/Hint: Vector index -- FAISS/pgvector alternatif cozumler)

  Referans: src/retrieval.py -> find_relevant_chunks()
  Sonraki / Next: exercises/week4/01_llm_warmup.py
""")


if __name__ == "__main__":
    main()
