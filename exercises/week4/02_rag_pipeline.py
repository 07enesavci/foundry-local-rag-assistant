"""
Hafta 4, Egzersiz 2: Tam RAG Pipeline / Week 4, Exercise 2: Full RAG Pipeline
===============================================================================
Hafta 3'te ogrendiklerini birlestir: chunk → embed → store → retrieve → generate.
Combine Week 3 learnings: chunk → embed → store → retrieve → generate.

Bu egzersiz Phase 2'nin kalbidiir — tam RAG pipeline'ini sifirdan kur.
This exercise is the heart of Phase 2 — build a full RAG pipeline from scratch.

Foundry Local GEREKTIRIR / Requires Foundry Local (her iki model / both models)
Calisma suresi / Runtime: ~3-5 dakika
"""

import json
import math
import os
import sqlite3
import sys
import time

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# =============================================================================
# BILGI TABANI / KNOWLEDGE BASE
# Gercek projede bunlar docs/*.txt dosyalarindan gelir.
# In the real project these come from docs/*.txt files.
# =============================================================================

DOCUMENTS = [
    {
        "source": "ai_fundamentals.txt",
        "content": """Yapay zeka (AI), insan benzeri gorevleri gerceklestirebilen bilgisayar sistemlerini ifade eder.
Makine ogrenimi, derin ogrenme ve buyuk dil modelleri (LLM) yapay zekanin alt alanlaridir.

Buyuk dil modelleri (LLM), milyarlarca parametreyle egitilmis sinir aglarıdır.
GPT-4, Claude, Phi gibi modeller metni anlayabilir ve uretebilir.
LLM'ler hallucination uretebilir — bilmedikleri konularda yanlis bilgi verebilirler.""",
    },
    {
        "source": "rag_technique.txt",
        "content": """RAG (Retrieval-Augmented Generation), LLM'leri dis bilgi kaynaklariyla guclendiren bir tekniktir.
RAG, modelin egitim verisi disindaki bilgilere erisimini saglar.
Bu sayede model, belgelere dayali dogrulukla cevaplar uretebilir.

RAG pipeline adimları:
1. Belgeleri parcala (chunking)
2. Her parçayi vektore donustur (embedding)
3. Vektörleri veritabanina kaydet (storage)
4. Sorgu için en yakin vektorleri bul (retrieval)
5. Bulunan parcalari kullanarak LLM ile cevap uret (generation)""",
    },
    {
        "source": "microsoft_foundry.txt",
        "content": """Microsoft Foundry Local, yerel cihazlarda LLM calistirmak icin bir SDK ve runtime saglar.
Foundry Local ile modeller internetsiz, bulut bagimli olmadan calisir.
GPU gerektirmez — CPU ve NPU destekli calisma saglar.

Desteklenen modeller: phi-3.5-mini, phi-3-mini, qwen3-embedding-0.6b ve daha fazlasi.
Foundry Local SDK, Python, C# ve JavaScript icin mevcuttur.
Kurulum: pip install foundry-local-sdk""",
    },
    {
        "source": "sqlite_guide.txt",
        "content": """SQLite, sunucu gerektirmeyen dosya tabanli bir veritabanidir.
Tek bir .db dosyasinda tum verileri saklar.
Python'a dahildir — ek kurulum gerekmez.

RAG uygulamalarinda SQLite, metin parcalarini (chunk) ve embedding vektorlerini saklamak icin idealdir.
Vektorler JSON dizisi olarak TEXT alaninda saklanabilir.
Kucuk ve orta olcekli projeler icin yeterince hizlidir.""",
    },
]

DB_PATH = "rag_pipeline_demo.db"


# =============================================================================
# YARDIMCI FONKSIYONLAR / HELPER FUNCTIONS
# (Hafta 3'ten alindi / Taken from Week 3)
# =============================================================================

def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x * x for x in a))
    mag_b = math.sqrt(sum(x * x for x in b))
    return dot / (mag_a * mag_b) if mag_a and mag_b else 0.0


def split_into_chunks(text: str, chunk_size: int = 300) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""
    for para in paragraphs:
        if len(current) + len(para) + 2 <= chunk_size:
            current = (current + "\n\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            current = para
    if current:
        chunks.append(current)
    return chunks


# =============================================================================
# ADIM 1: INGEST (Chunk + Embed + Store)
# =============================================================================

class RAGPipeline:
    """Basit RAG pipeline sinifi. / Simple RAG pipeline class."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None
        self.emb_client = None
        self.chat_client = None

    # ----- Setup -----

    def init_db(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.execute("""
            CREATE TABLE chunks (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                source    TEXT,
                content   TEXT,
                embedding TEXT
            )
        """)
        self.conn.commit()

    def load_models(self):
        from foundry_local_sdk import FoundryLocalManager, Configuration
        config = Configuration(app_name="rag-pipeline-demo")
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        print("  [Model] Embedding modeli yukleniyor / Loading embedding model...")
        emb_model = manager.catalog.get_model("qwen3-embedding-0.6b")
        emb_model.download()
        emb_model.load()
        self.emb_client = emb_model.get_embedding_client()

        print("  [Model] Chat modeli yukleniyor / Loading chat model...")
        chat_model = manager.catalog.get_model("phi-3.5-mini")
        chat_model.download()
        chat_model.load()
        self.chat_client = chat_model.get_chat_client()

    # ----- Phase 1: Ingest -----

    def ingest(self, documents: list[dict]) -> int:
        """Belgeleri parcala, embed et, kaydet. / Chunk, embed, and store documents."""
        total = 0
        for doc in documents:
            chunks = split_into_chunks(doc["content"])
            for chunk in chunks:
                resp = self.emb_client.generate_embedding(chunk)
                embedding = resp.data[0].embedding
                self.conn.execute(
                    "INSERT INTO chunks (source, content, embedding) VALUES (?,?,?)",
                    (doc["source"], chunk, json.dumps(embedding)),
                )
                total += 1
        self.conn.commit()
        return total

    # ----- Phase 2: Retrieve -----

    def retrieve(self, query: str, top_k: int = 3) -> list[dict]:
        """Sorguya en yakin chunk'lari getir. / Return top_k chunks most similar to query."""
        resp = self.emb_client.generate_embedding(query)
        query_vec = resp.data[0].embedding

        rows = self.conn.execute("SELECT source, content, embedding FROM chunks").fetchall()
        scored = []
        for source, content, emb_json in rows:
            emb = json.loads(emb_json)
            score = cosine_similarity(query_vec, emb)
            scored.append({"source": source, "content": content, "score": score})

        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    # ----- Phase 3: Generate -----

    def generate(self, query: str, context_chunks: list[dict]) -> str:
        """Retrieved chunk'lari kullanarak LLM ile cevap uret. / Generate answer using retrieved chunks."""
        context = "\n\n---\n\n".join(
            f"[Kaynak/Source: {c['source']}]\n{c['content']}" for c in context_chunks
        )
        messages = [
            {
                "role": "system",
                "content": (
                    "Asagidaki baglamdaki bilgileri kullanarak soruyu yanıtla. "
                    "Baglamda yoksa 'Bu bilgi baglam icinde yer almamaktadir.' de. "
                    "Her zaman kaynagi belirt. "
                    "/ Answer using ONLY the provided context. "
                    "If not found, say 'That information is not in the context.' "
                    "Always cite the source."
                ),
            },
            {
                "role": "user",
                "content": f"Bagiam/Context:\n{context}\n\nSoru/Question: {query}",
            },
        ]
        response = self.chat_client.complete_chat(messages)
        return response.choices[0].message.content

    # ----- Full Pipeline -----

    def ask(self, query: str, top_k: int = 3, verbose: bool = True) -> str:
        """Tam RAG pipeline: retrieve + generate. / Full RAG pipeline: retrieve + generate."""
        t0 = time.time()

        # Retrieve
        chunks = self.retrieve(query, top_k=top_k)

        if verbose:
            print(f"\n  [RETRIEVE] En iyi {top_k} chunk / Top {top_k} chunks:")
            for i, c in enumerate(chunks, 1):
                print(f"    {i}. [{c['score']:.3f}] {c['source']}: {c['content'][:70]}...")

        # Generate
        if verbose:
            print("  [GENERATE] LLM cevap uretiyor / LLM generating answer...")

        answer = self.generate(query, chunks)
        elapsed = time.time() - t0

        if verbose:
            print(f"  [DONE] {elapsed:.1f}s")

        return answer


# =============================================================================
# ANA PROGRAM / MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("HAFTA 4 - EGZERSIZ 2: Tam RAG Pipeline / Full RAG Pipeline")
    print("=" * 60)

    pipeline = RAGPipeline(DB_PATH)

    # ── 1. Setup ──
    print("\n[1] Baslangic kurulumu / Setup...")
    pipeline.init_db()
    pipeline.load_models()
    print("    Hazir / Ready")

    # ── 2. Ingest ──
    print("\n[2] Belgeleri icerige aktarma / Ingesting documents...")
    count = pipeline.ingest(DOCUMENTS)
    print(f"    {count} chunk veritabanina eklendi / {count} chunks stored in DB")

    # ── 3. Test sorguları ──
    TEST_QUERIES = [
        "RAG nedir ve ne ise yarar?",
        "Foundry Local'i nasil kurabilirim?",
        "SQLite neden RAG icin uygundur?",
        "Hallucination problemi nasil onlenir?",
    ]

    print("\n" + "=" * 60)
    print("TEST SORGULARI / TEST QUERIES")
    print("=" * 60)

    for query in TEST_QUERIES:
        print(f"\nSoru/Question: {query}")
        print("-" * 50)
        answer = pipeline.ask(query, top_k=2, verbose=True)
        print(f"\nCevap/Answer:\n{answer}")
        print()

    # ── 4. Bilinmeyen soru ──
    print("=" * 60)
    print("BILINMEYEN SORU TESTI / UNKNOWN QUESTION TEST")
    print("=" * 60)
    unknown = "Istanbul'un nufusu kac kisidir?"
    print(f"Soru: {unknown}")
    answer = pipeline.ask(unknown, verbose=False)
    print(f"Cevap: {answer}")
    print("\nBeklenen / Expected: Baglamda yok / Not in context")

    print("\n" + "=" * 60)
    print("Phase 2 Pipeline Tamamlandi / Phase 2 Pipeline Complete!")
    print("Bu pipeline src/ klasorunun basitlestirilmis versiyonudur.")
    print("This pipeline is a simplified version of the src/ folder.")
    print("Karsilastir / Compare:")
    print("  src/ingest.py    -> RAGPipeline.ingest()")
    print("  src/retrieval.py -> RAGPipeline.retrieve()")
    print("  src/llm.py       -> RAGPipeline.generate()")
    print("=" * 60)

    # -----------------------------------------------------------------
    # GOREV / TASK
    # -----------------------------------------------------------------
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. EKLE: DOCUMENTS listesine kendi yazdigin bir belge ekle.
     ADD: Add a document you wrote yourself to DOCUMENTS.

  2. DEGISTIR: top_k=2 yerine top_k=1 kullan. Cevap kalitesi nasil degisiyor?
     CHANGE: Use top_k=1 instead of 2. How does answer quality change?

  3. INCELE: RAGPipeline.generate() icindeki system prompt'u oku.
     Neden 'sadece baglamdaki bilgiyi kullan' diyoruz?
     STUDY: Read the system prompt in RAGPipeline.generate().
     Why do we say 'use only information from context'?

  4. KARSILASTIR: src/llm.py ve RAGPipeline.generate() arasindaki farki bul.
     COMPARE: Find the differences between src/llm.py and RAGPipeline.generate().

  Sonraki / Next: 03_cli_chatbot.py
""")


if __name__ == "__main__":
    main()
