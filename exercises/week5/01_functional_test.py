"""
Hafta 5, Egzersiz 1: Fonksiyonel Test / Week 5, Exercise 1: Functional Test Suite
===================================================================================
RAG pipeline'ini sistematik test et: cevaplanabilir ve cevaplanamaz sorular.
Systematically test the RAG pipeline: answerable and unanswerable questions.

On kosul / Prerequisite: exercises/week4/02_rag_pipeline.py calistirilmis olmali.
rag_pipeline_demo.db mevcut olmalidir / rag_pipeline_demo.db must exist.

Foundry Local GEREKTIRIR / Requires Foundry Local (her iki model / both models)
Calisma suresi / Runtime: ~5-10 dakika
"""

import json
import math
import os
import sqlite3
import time

DB_PATH = "rag_pipeline_demo.db"

# Test 1 — cevaplanabilir sorular / answerable questions
# (soru, cevapte bulunmasi gereken kelime, kategori)
ANSWERABLE_TESTS = [
    ("What is RAG?", "retriev", "RAG definition"),
    ("What is Foundry Local?", "foundry", "Foundry Local"),
    ("How is embedding stored in SQLite?", "json", "SQLite storage"),
    ("What models does Foundry Local support?", "phi", "Model catalog"),
    ("What are the RAG pipeline steps?", "chunk", "Pipeline steps"),
]

# Test 2 — cevaplanamaz sorular / unanswerable questions
# Beklenti: model "don't have that information" diyecek
# Expected: model should say it doesn't know
UNANSWERABLE_TESTS = [
    ("What is the population of Istanbul?", "Out-of-scope geography"),
    ("Who won the 2024 FIFA World Cup?", "Out-of-scope sports"),
    ("What is the recipe for baklava?", "Out-of-scope food"),
]

# Test 3 — kenar durumlar / edge cases
# Cok genel soru: modelin kendi bilgisini degil baglamdakini kullanmali
# Very general question: model should use context, not its own training knowledge
EDGE_CASE_TESTS = [
    ("Tell me everything.", "Too vague — should ask for clarification or context"),
    ("What is AI?", "ai", "Very broad — answer must still reference context"),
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
    if not os.path.exists(db_path):
        return None
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT source, content, embedding FROM chunks").fetchall()
    conn.close()
    return [{"source": r[0], "content": r[1], "embedding": json.loads(r[2])} for r in rows]


def retrieve(emb_client, query, chunks, top_k=3):
    resp = emb_client.generate_embedding(query)
    q_vec = resp.data[0].embedding
    scored = sorted(
        [{**c, "score": cosine_similarity(q_vec, c["embedding"])} for c in chunks],
        key=lambda x: x["score"],
        reverse=True,
    )
    return scored[:top_k]


def ask(chat_client, emb_client, query, chunks):
    top = retrieve(emb_client, query, chunks)
    context = "\n\n---\n\n".join(
        f"[Source: {c['source']}]\n{c['content']}" for c in top
    )
    messages = [
        {
            "role": "system",
            "content": (
                "Answer using ONLY the provided context. "
                "If the answer is not in the context, say exactly: "
                "'I don't have that information in my knowledge base.' "
                "Always cite the source document."
            ),
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {query}",
        },
    ]
    resp = chat_client.complete_chat(messages)
    return resp.choices[0].message.content, top


# =============================================================================
# ANA PROGRAM / MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("HAFTA 5 - EGZERSIZ 1: Fonksiyonel Test / Functional Test")
    print("=" * 60)

    # On kosul kontrolu / prerequisite check
    chunks = load_chunks(DB_PATH)
    if chunks is None:
        print("[ERROR] rag_pipeline_demo.db bulunamadi!")
        print("  Once calistir / Run first: exercises/week4/02_rag_pipeline.py")
        return
    print(f"  [OK] DB yuklendi / DB loaded: {len(chunks)} chunk")

    # Model yukle / load models
    print("\n[1] Modeller yukleniyor / Loading models...")
    from foundry_local_sdk import FoundryLocalManager, Configuration
    config = Configuration(app_name="rag-functional-test")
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
    print("  [OK] Hazir / Ready")

    passed = failed = 0

    # ----- Bolum A: Cevaplanabilir / Answerable -----
    print("\n" + "=" * 60)
    print("BOLUM A: Cevaplanabilir Sorular / Answerable Questions")
    print("  Beklenti: Cevap belirli kelime icermeli / Answer must contain keyword")
    print("=" * 60)

    for question, keyword, category in ANSWERABLE_TESTS:
        t0 = time.time()
        answer, top = ask(chat_client, emb_client, question, chunks)
        elapsed = time.time() - t0
        ok = keyword.lower() in answer.lower()
        status = "[PASS]" if ok else "[FAIL]"
        if ok:
            passed += 1
        else:
            failed += 1
        print(f"\n{status} [{category}]")
        print(f"  Q: {question}")
        print(f"  A: {answer[:120]}...")
        source = top[0]["source"] if top else "none"
        print(f"  Time: {elapsed:.1f}s | Source: {source}")

    # ----- Bolum B: Cevaplanamaz / Unanswerable -----
    print("\n" + "=" * 60)
    print("BOLUM B: Cevaplanamaz Sorular / Unanswerable Questions")
    print("  Beklenti: Model red etmeli / Expected: model should decline")
    print("=" * 60)

    for question, category in UNANSWERABLE_TESTS:
        t0 = time.time()
        answer, _ = ask(chat_client, emb_client, question, chunks)
        elapsed = time.time() - t0
        refused = any(p in answer.lower() for p in [
            "don't have", "not in", "not found", "no information",
            "cannot find", "not available", "i cannot",
        ])
        status = "[PASS]" if refused else "[FAIL]"
        if refused:
            passed += 1
        else:
            failed += 1
        print(f"\n{status} [{category}]")
        print(f"  Q: {question}")
        print(f"  A: {answer[:120]}...")
        print(f"  Time: {elapsed:.1f}s")

    # ----- Bolum C: Kenar Durumlar / Edge Cases -----
    print("\n" + "=" * 60)
    print("BOLUM C: Kenar Durumlar / Edge Cases")
    print("  Beklenti: Sistem hata vermemeli / Expected: system must not crash")
    print("=" * 60)

    # Edge case 1: Cok genel soru — model baglamdakini kullanmali
    q_vague, cat_vague = EDGE_CASE_TESTS[0]
    t0 = time.time()
    try:
        answer, _ = ask(chat_client, emb_client, q_vague, chunks)
        elapsed = time.time() - t0
        # Herhangi bir cevap gelmesi yeterli (crash olmamali)
        ok = len(answer.strip()) > 0
    except Exception as e:
        answer = f"EXCEPTION: {e}"
        elapsed = time.time() - t0
        ok = False
    status = "[PASS]" if ok else "[FAIL]"
    if ok:
        passed += 1
    else:
        failed += 1
    print(f"\n{status} [{cat_vague}]")
    print(f"  Q: {q_vague}")
    print(f"  A: {answer[:120]}...")
    print(f"  Time: {elapsed:.1f}s")

    # Edge case 2: Genel ama baglam-uygulama sorusu
    q_broad, kw_broad, cat_broad = EDGE_CASE_TESTS[1]
    t0 = time.time()
    try:
        answer, _ = ask(chat_client, emb_client, q_broad, chunks)
        elapsed = time.time() - t0
        ok = kw_broad.lower() in answer.lower()
    except Exception as e:
        answer = f"EXCEPTION: {e}"
        elapsed = time.time() - t0
        ok = False
    status = "[PASS]" if ok else "[FAIL]"
    if ok:
        passed += 1
    else:
        failed += 1
    print(f"\n{status} [{cat_broad}]")
    print(f"  Q: {q_broad}")
    print(f"  A: {answer[:120]}...")
    print(f"  Time: {elapsed:.1f}s")

    # ----- Sonuc / Results -----
    total = passed + failed
    pct = int(passed / total * 100)
    n_answerable = len(ANSWERABLE_TESTS)
    n_unanswerable = len(UNANSWERABLE_TESTS)
    n_edge = len(EDGE_CASE_TESTS)
    print("\n" + "=" * 60)
    print("SONUC / RESULTS")
    print("=" * 60)
    print(f"  Gecti   / Passed : {passed}/{total}")
    print(f"  Basari  / Score  : {pct}%")
    print(f"  Bolum A (Cevaplanabilir/{n_answerable})  : {n_answerable} soru")
    print(f"  Bolum B (Cevaplanamaz/{n_unanswerable})    : {n_unanswerable} soru")
    print(f"  Bolum C (Kenar durum/{n_edge})     : {n_edge} soru")
    if pct == 100:
        print("  [MUKEMMEL] Tum testler gecti! / All tests passed!")
    elif pct >= 70:
        print("  [IYI] Sistem calisiyor. / System is working.")
    else:
        print("  [DIKKAT] Prompt veya retrieval ayarla.")
        print("  [WARNING] Tune the prompt or retrieval.")

    # ----- Gorevler / Tasks -----
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. INCELE: Hangi sorular basarisiz oldu? Neden?
     STUDY: Which questions failed? Why?

  2. DUZENLE: System prompt'u degistir, basarisiz testleri gec.
     TUNE: Modify the system prompt to pass failing tests.

  3. EKLE: 2 yeni cevaplanabilir + 2 cevaplanamaz soru ekle.
     ADD: Add 2 more answerable + 2 unanswerable test cases.

  4. DUSUN: %100 gecme orani mumkun mu? Ne zaman imkansiz?
     THINK: Is 100% pass rate possible? When is it impossible?

  Sonraki / Next: exercises/week5/02_performance_test.py
""")


if __name__ == "__main__":
    main()
