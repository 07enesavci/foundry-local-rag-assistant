"""
HAFTA 1 - EGZERSİZ 2: RAG'ı Elle Simüle Et
WEEK 1  - EXERCISE 2: Simulate RAG Manually

RAG = Retrieve → Augment → Generate
Bu egzersizde LLM olmadan RAG'ın 3 adımını elle yapıyoruz.
In this exercise we perform RAG's 3 steps manually without an LLM.
"""

import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ── Bilgi tabanımız / Our knowledge base ────────────────────────────────────
# Gerçek projede bunlar SQLite'tan gelir.
# In the real project these come from SQLite.
KNOWLEDGE_BASE = [
    {
        "id": 1,
        "source": "python_basics.txt",
        "content": "Python is a high-level, interpreted programming language known for its simplicity."
    },
    {
        "id": 2,
        "source": "rag_explained.txt",
        "content": "RAG stands for Retrieval-Augmented Generation. It retrieves relevant documents before generating answers."
    },
    {
        "id": 3,
        "source": "foundry_local_guide.txt",
        "content": "Foundry Local allows running LLMs completely offline on your device without any cloud account."
    },
    {
        "id": 4,
        "source": "python_basics.txt",
        "content": "Python supports integers, floats, strings, booleans, lists, and dictionaries as data types."
    },
    {
        "id": 5,
        "source": "rag_explained.txt",
        "content": "The main benefit of RAG is reduced hallucination because answers are grounded in real documents."
    },
]


def step1_retrieve(query: str, top_k: int = 2) -> list:
    """
    ADIM 1: GERİ AL (RETRIEVE)
    STEP 1: RETRIEVE

    TR: Sorgudaki anahtar kelimelere göre en alakalı belgeleri bul.
        Gerçek RAG'da bu cosine similarity ile yapılır (Hafta 2'de göreceksin).
        Şimdilik basit anahtar kelime eşleştirmesi kullanıyoruz.

    EN: Find the most relevant documents based on keywords in the query.
        Real RAG does this with cosine similarity (you'll see this in Week 2).
        For now we use simple keyword matching.
    """
    query_words = set(query.lower().split())
    scored = []
    for doc in KNOWLEDGE_BASE:
        doc_words = set(doc["content"].lower().split())
        # Kesişim skoru / Intersection score
        score = len(query_words & doc_words)
        scored.append({**doc, "score": score})

    # En yüksek skorlu belgeleri döndür / Return highest scored docs
    scored.sort(key=lambda x: x["score"], reverse=True)
    return [d for d in scored if d["score"] > 0][:top_k]


def step2_augment(query: str, retrieved_docs: list) -> str:
    """
    ADIM 2: ZENGİNLEŞTİR (AUGMENT)
    STEP 2: AUGMENT

    TR: Alınan belgeleri kullanıcı sorusuyla birleştirerek
        LLM'e gönderilecek prompt'u oluştur.

    EN: Combine retrieved documents with the user query to
        build the prompt that will be sent to the LLM.
    """
    context = "\n\n".join(
        f"[Kaynak/Source: {d['source']}]\n{d['content']}"
        for d in retrieved_docs
    )
    prompt = (
        f"Aşağıdaki bağlamı kullanarak soruyu yanıtla.\n"
        f"Answer the question using only the context below.\n\n"
        f"BAĞLAM / CONTEXT:\n{context}\n\n"
        f"SORU / QUESTION: {query}"
    )
    return prompt


def step3_generate(prompt: str) -> str:
    """
    ADIM 3: ÜRET (GENERATE)
    STEP 3: GENERATE

    TR: Gerçekte bu adım Foundry Local LLM tarafından yapılır.
        Şimdilik biz "LLM" rolünü oynuyoruz — prompt'u okuyup cevap veriyoruz.

    EN: In reality this step is done by the Foundry Local LLM.
        For now WE play the "LLM" role — we read the prompt and answer it.
    """
    print("\n" + "=" * 60)
    print("  [YOU] SEN / YOU = LLM ROLUNDE / PLAYING LLM ROLE")
    print("=" * 60)
    print("\nBu prompt LLM'e gonderilecek / This prompt would be sent to LLM:")
    print("-" * 60)
    print(prompt)
    print("-" * 60)
    answer = input("\nLLM olarak cevabını yaz / Write your answer as the LLM:\n> ")
    return answer


def simulate_rag(query: str):
    print("\n" + "=" * 60)
    print(f"  SORU / QUERY: {query}")
    print("=" * 60)

    # Adim 1 / Step 1
    print("\n[>>] ADIM 1 / STEP 1: RETRIEVE")
    docs = step1_retrieve(query)
    if not docs:
        print("  [!] Alakali belge bulunamadi / No relevant documents found")
        return
    for d in docs:
        print(f"  [OK] [{d['score']} eslesme/match] {d['source']}: {d['content'][:60]}...")

    # Adim 2 / Step 2
    print("\n[>>] ADIM 2 / STEP 2: AUGMENT")
    prompt = step2_augment(query, docs)
    print("  [OK] Prompt olusturuldu / Prompt built")

    # Adim 3 / Step 3
    print("\n[>>] ADIM 3 / STEP 3: GENERATE")
    answer = step3_generate(prompt)

    print("\n" + "=" * 60)
    print("  [#] OZET / SUMMARY")
    print("=" * 60)
    print(f"  Soru / Query    : {query}")
    print(f"  Kaynaklar / Src : {[d['source'] for d in docs]}")
    print(f"  Cevap / Answer  : {answer}")


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — RAG Simülasyonu / RAG Simulation")
    print("=" * 60)
    print("\nBu egzersizde SEN LLM rolünü oynayacaksın!")
    print("In this exercise YOU will play the role of the LLM!\n")

    sorular = [
        "What is RAG?",
        "How does Foundry Local work offline?",
    ]
    for soru in sorular:
        simulate_rag(soru)
        print()

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: KNOWLEDGE_BASE listesine kendi dokümanını ekle ve yeni bir soru sor.
    # EN: Add your own document to KNOWLEDGE_BASE and ask a new question.
