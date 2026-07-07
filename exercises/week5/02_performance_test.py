"""
Hafta 5, Egzersiz 2: Performans Testi / Week 5, Exercise 2: Performance Test
=============================================================================
RAG pipeline'inin yanit surelerini olc ve analiz et.
Measure and analyze RAG pipeline response times.

On kosul / Prerequisite: exercises/week4/02_rag_pipeline.py calistirilmis olmali.
Foundry Local GEREKTIRIR / Requires Foundry Local
Calisma suresi / Runtime: ~8-15 dakika
"""

import json
import math
import os
import sqlite3
import time

DB_PATH = "rag_pipeline_demo.db"

TEST_QUERIES = [
    "What is RAG and why is it useful?",
    "How does Foundry Local work offline?",
    "What is cosine similarity used for?",
    "How are embeddings stored in SQLite?",
    "What are the benefits of chunking documents?",
]


# =============================================================================
# YARDIMCI FONKSIYONLAR / HELPER FUNCTIONS
# =============================================================================

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x * x for x in a))
    mag_b = math.sqrt(sum(x * x for x in b))
    return dot / (mag_a * mag_b) if mag_a and mag_b else 0.0


def load_chunks(db_path):
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT source, content, embedding FROM chunks").fetchall()
    conn.close()
    return [{"source": r[0], "content": r[1], "embedding": json.loads(r[2])} for r in rows]


def bar(val, max_val, width=20):
    """Basit ASCII sutun grafigi / Simple ASCII bar chart."""
    filled = int(val / max_val * width) if max_val > 0 else 0
    return "[" + "#" * filled + "." * (width - filled) + "]"


# =============================================================================
# ANA PROGRAM / MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("HAFTA 5 - EGZERSIZ 2: Performans Testi / Performance Test")
    print("=" * 60)

    if not os.path.exists(DB_PATH):
        print("[ERROR] rag_pipeline_demo.db bulunamadi!")
        print("  Once calistir / Run first: exercises/week4/02_rag_pipeline.py")
        return

    chunks = load_chunks(DB_PATH)
    print(f"  [OK] DB: {len(chunks)} chunk yuklendi / loaded")

    # Model yukle / load models
    print("\n[1] Modeller yukleniyor / Loading models...")
    from foundry_local_sdk import FoundryLocalManager, Configuration
    config = Configuration(app_name="rag-perf-test")
    FoundryLocalManager.initialize(config)
    mgr = FoundryLocalManager.instance

    emb_model = mgr.catalog.get_model("qwen3-embedding-0.6b")
    emb_model.download()
    emb_model.load()
    emb_client = emb_model.get_embedding_client()

    chat_model = mgr.catalog.get_model("phi-3.5-mini")
    chat_model.download()
    chat_model.load()
    chat_client = chat_model.get_chat_client()
    print("  [OK] Hazir / Ready\n")

    timings = []

    # ----- Olcum dongusu / Measurement loop -----
    print("=" * 60)
    print("OLCUMLER / MEASUREMENTS")
    print("=" * 60)

    for i, query in enumerate(TEST_QUERIES, 1):
        print(f"\nSorgu {i}/{len(TEST_QUERIES)}: {query[:50]}...")

        # Adim 1: Embedding suresi / Embedding time
        t0 = time.time()
        resp = emb_client.generate_embedding(query)
        q_vec = resp.data[0].embedding
        t_embed = time.time() - t0

        # Adim 2: Arama suresi / Search time
        t1 = time.time()
        scored = sorted(
            [{**c, "score": cosine_similarity(q_vec, c["embedding"])} for c in chunks],
            key=lambda x: x["score"],
            reverse=True,
        )[:3]
        t_search = time.time() - t1

        # Adim 3: Uretim suresi / Generation time
        context = "\n\n---\n\n".join(
            f"[Source: {c['source']}]\n{c['content']}" for c in scored
        )
        messages = [
            {"role": "system", "content": (
                "Answer using ONLY the provided context. "
                "If not found say 'I don't have that information.' "
                "Cite the source."
            )},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"},
        ]
        t2 = time.time()
        chat_client.complete_chat(messages)
        t_gen = time.time() - t2

        t_total = t_embed + t_search + t_gen
        timings.append({
            "query": query,
            "t_embed": t_embed,
            "t_search": t_search,
            "t_gen": t_gen,
            "t_total": t_total,
        })

        print(f"  Embedding : {t_embed:.2f}s")
        print(f"  Search    : {t_search:.4f}s")
        print(f"  Generate  : {t_gen:.2f}s")
        print(f"  TOPLAM    : {t_total:.2f}s")

    # ----- Ozet istatistikler / Summary statistics -----
    totals = [t["t_total"]   for t in timings]
    embeds = [t["t_embed"]   for t in timings]
    gens   = [t["t_gen"]     for t in timings]
    max_t  = max(totals)

    print("\n" + "=" * 60)
    print("OZET / SUMMARY")
    print("=" * 60)
    print(f"  Ortalama / Avg : {sum(totals)/len(totals):.2f}s")
    print(f"  En hizli / Min : {min(totals):.2f}s")
    print(f"  En yavas / Max : {max_t:.2f}s")
    print(f"  Embed ort.     : {sum(embeds)/len(embeds):.2f}s")
    print(f"  Generate ort.  : {sum(gens)/len(gens):.2f}s")

    print("\nGORSEL / VISUAL (# = yanit suresi / response time):")
    for t in timings:
        b = bar(t["t_total"], max_t)
        print(f"  {b} {t['t_total']:.2f}s  {t['query'][:30]}...")

    # ----- Dagılım analizi / Breakdown analysis -----
    total_sum  = sum(totals)
    embed_pct  = sum(embeds) / total_sum * 100
    gen_pct    = sum(gens)   / total_sum * 100
    search_pct = 100 - embed_pct - gen_pct

    print("\nDAGILIM / BREAKDOWN:")
    print(f"  Embedding  {bar(embed_pct, 100, 15)} {embed_pct:.1f}%")
    print(f"  Search     {bar(search_pct, 100, 15)} {search_pct:.1f}%")
    print(f"  Generate   {bar(gen_pct, 100, 15)} {gen_pct:.1f}%")

    if gen_pct > 80:
        print("\n  [BILGI] Surenin cogu LLM generation'da gecıyor.")
        print("  [INFO] Most time is spent on LLM generation.")
        print("  Optimize: Daha kucuk model veya daha az top_k kullan.")
        print("  Optimize: Use a smaller model or lower top_k.")
    elif embed_pct > 40:
        print("\n  [BILGI] Embedding asamasi onemli bir darbogazdir.")
        print("  [INFO] Embedding step is a notable bottleneck.")
        print("  Optimize: Sorgu embedding'ini cache'le.")
        print("  Optimize: Cache the query embedding.")

    # ----- Gorevler / Tasks -----
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. KARSILASTIR: top_k=1 vs top_k=5 performansini olc.
     COMPARE: Measure performance with top_k=1 vs top_k=5.

  2. OPTIMIZE: Embeddingi onceden hesapla ve kaydet.
     Sorgu basina embed adimini kaldir. Ne kadar hizlaniyor?
     OPTIMIZE: Pre-compute and save embeddings.
     Remove embed step per query. How much faster is it?

  3. OLC: 10 sorgu calistir. Ilk vs sonraki sorgular kac saniye?
     (Model ilk yuklemeden sonra daha hizli calisir.)
     MEASURE: Run 10 queries. Compare first vs subsequent times.
     (Model runs faster after initial load.)

  4. HEDEF: Ortalama yanit suresi 5 sn alti mumkun mu?
     TARGET: Is an average response time under 5s achievable?

  Sonraki / Next: exercises/week6/01_project_checklist.py
""")


if __name__ == "__main__":
    main()
