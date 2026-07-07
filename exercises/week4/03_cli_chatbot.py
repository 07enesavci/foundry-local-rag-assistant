"""
Hafta 4, Egzersiz 3: CLI Chatbot / Week 4, Exercise 3: CLI Chatbot
====================================================================
Tam calisir terminal tabanli RAG chatbot — soru-cevap dongusu,
kaynak gosterimi ve konusma gecmisi ile.

Fully working terminal-based RAG chatbot — question-answer loop,
source citation and conversation history.

Onkosul / Prerequisite: 02_rag_pipeline.py calistirilmis olmali (DB hazir)
                        02_rag_pipeline.py must have been run (DB ready)

Foundry Local GEREKTIRIR / Requires Foundry Local (her iki model)
"""

import json
import math
import os
import sqlite3
import time

DB_PATH = "rag_pipeline_demo.db"

BANNER = r"""
  ____      _         ____      _         _   ____        _
 |  _ \    / \       / ___|    | |__  ___| |_| __ )  ___ | |_
 | |_) |  / _ \  __ | |     __| '_ \/ __| __|  _ \ / _ \| __|
 |  _ <  / ___ \/ _|| |___ |__| | | \__ \ |_| |_) | (_) | |_
 |_| \_\/_/   \_\___|\____|   |_| |_|___/\__|____/ \___/ \__|

  Microsoft Foundry Local  |  RAG Chatbot  |  100% Offline
"""


# =============================================================================
# COSINE + UTILS (bagimsiz / standalone)
# =============================================================================

def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x * x for x in a))
    mag_b = math.sqrt(sum(x * x for x in b))
    return dot / (mag_a * mag_b) if mag_a and mag_b else 0.0


# =============================================================================
# CHATBOT SINIFI / CHATBOT CLASS
# =============================================================================

class CLIChatbot:
    """Terminal RAG chatbotu. / Terminal RAG chatbot."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.emb_client = None
        self.chat_client = None
        self.history: list[dict] = []  # Konusma gecmisi / Conversation history
        self.stats = {"questions": 0, "total_time": 0.0}

    # ----- Model Yukleme / Model Loading -----

    def load_models(self) -> None:
        print("  Modeller yukleniyor / Loading models...")
        from foundry_local_sdk import FoundryLocalManager, Configuration
        config = Configuration(app_name="cli-chatbot")
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        emb = manager.catalog.get_model("qwen3-embedding-0.6b")
        emb.download(); emb.load()
        self.emb_client = emb.get_embedding_client()

        chat = manager.catalog.get_model("phi-3.5-mini")
        chat.download(); chat.load()
        self.chat_client = chat.get_chat_client()
        print("  Hazir / Ready\n")

    # ----- DB Kontrolu / DB Check -----

    def check_db(self) -> int:
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(
                f"Veritabani bulunamadi: {self.db_path}\n"
                f"Lutfen once 02_rag_pipeline.py calistirin.\n"
                f"Database not found. Please run 02_rag_pipeline.py first."
            )
        conn = sqlite3.connect(self.db_path)
        count = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        conn.close()
        return count

    # ----- Retrieval -----

    def retrieve(self, query: str, top_k: int = 3) -> list[dict]:
        resp = self.emb_client.generate_embedding(query)
        q_vec = resp.data[0].embedding

        conn = sqlite3.connect(self.db_path)
        rows = conn.execute("SELECT source, content, embedding FROM chunks").fetchall()
        conn.close()

        scored = []
        for source, content, emb_json in rows:
            emb = json.loads(emb_json)
            score = cosine_similarity(q_vec, emb)
            scored.append({"source": source, "content": content, "score": score})

        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    # ----- Generation -----

    def generate(self, query: str, chunks: list[dict]) -> str:
        context = "\n\n---\n\n".join(
            f"[Kaynak/Source: {c['source']} | Skor/Score: {c['score']:.3f}]\n{c['content']}"
            for c in chunks
        )
        messages = [
            {
                "role": "system",
                "content": (
                    "Sen yardimci bir AI asistanisin. Cevabi SADECE asagidaki baglamdaki "
                    "bilgileri kullanarak ver. Baglamda yoksa 'Bu konuda bilgim yok.' de. "
                    "Cevabinda her zaman kaynagi belirt (ornegin: 'rag_technique.txt dosyasina gore...'). "
                    "Kisa ve net ol. / You are a helpful AI assistant. Answer using ONLY the provided "
                    "context. If not found, say 'I don't have information on this.' "
                    "Always cite sources. Be concise."
                ),
            },
            {
                "role": "user",
                "content": f"Bagiam/Context:\n{context}\n\nSoru/Question: {query}",
            },
        ]
        response = self.chat_client.complete_chat(messages)
        return response.choices[0].message.content

    # ----- Ask -----

    def ask(self, query: str, show_sources: bool = True) -> str:
        t0 = time.time()
        chunks = self.retrieve(query)
        answer = self.generate(query, chunks)
        elapsed = time.time() - t0

        self.stats["questions"] += 1
        self.stats["total_time"] += elapsed

        self.history.append({"role": "user", "content": query})
        self.history.append({"role": "assistant", "content": answer, "sources": chunks, "time": elapsed})

        if show_sources:
            print("\n  [Kaynaklar / Sources]")
            for i, c in enumerate(chunks, 1):
                print(f"    {i}. {c['source']} (benzerlik/similarity: {c['score']:.3f})")
                print(f"       {c['content'][:80]}...")

        print(f"\n  [Sure / Time: {elapsed:.1f}s]")
        return answer

    # ----- Stats -----

    def print_stats(self) -> None:
        q = self.stats["questions"]
        t = self.stats["total_time"]
        avg = t / q if q > 0 else 0
        print(f"\n  Toplam soru   / Total questions : {q}")
        print(f"  Toplam sure   / Total time      : {t:.1f}s")
        print(f"  Ortalama sure / Average time     : {avg:.1f}s")

    # ----- Main Loop -----

    def run(self) -> None:
        print(BANNER)

        # DB kontrol
        chunk_count = self.check_db()
        print(f"  Bilgi tabani hazir / Knowledge base ready: {chunk_count} chunks")

        # Model yukle
        self.load_models()

        print("  Komutlar / Commands:")
        print("    'cik' / 'exit'    -- cikis / quit")
        print("    'gecmis' / 'hist' -- konusma gecmisi / conversation history")
        print("    'istat' / 'stats' -- istatistikler / statistics")
        print("    'kaynaklar aç'    -- kaynak gosterimini ac/kapat / toggle sources")
        print()

        show_sources = True

        while True:
            try:
                user_input = input("Soru / Question > ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\n\nCikiliyor / Exiting...")
                break

            if not user_input:
                continue

            low = user_input.lower()

            if low in ("cik", "exit", "quit", "q"):
                print("\nGorusuruz / Goodbye!")
                self.print_stats()
                break

            elif low in ("gecmis", "hist", "history"):
                print("\n  --- Konusma Gecmisi / History ---")
                for i, msg in enumerate(self.history):
                    role = "Sen/You" if msg["role"] == "user" else "Bot"
                    print(f"  [{role}] {msg['content'][:120]}")
                print()
                continue

            elif low in ("istat", "stats", "statistics"):
                self.print_stats()
                continue

            elif low in ("kaynaklar ac", "toggle sources"):
                show_sources = not show_sources
                print(f"  Kaynak gosterimi / Source display: {'ACIK/ON' if show_sources else 'KAPALI/OFF'}\n")
                continue

            # Normal soru
            print("\n  Aranıyor / Searching knowledge base...")
            answer = self.ask(user_input, show_sources=show_sources)
            print(f"\n  Cevap / Answer:\n  {answer}\n")
            print("-" * 60)


# =============================================================================
# ANA PROGRAM / MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("HAFTA 4 - EGZERSIZ 3: CLI Chatbot")
    print("=" * 60)

    try:
        bot = CLIChatbot(DB_PATH)
        bot.run()
    except FileNotFoundError as e:
        print(f"\nHATA / ERROR: {e}")
        print("Cozum / Fix: python exercises/week4/02_rag_pipeline.py")

    # -----------------------------------------------------------------
    # GOREV / TASK (sadece erken cikista gozukur / shown on early exit)
    # -----------------------------------------------------------------
    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. DENE: 5 farkli soru sor ve kaynak skorlarini karsilastir.
     TRY: Ask 5 different questions and compare source scores.

  2. DENE: Bilgi tabaninda olmayan bir soru sor (ornegin: "Ispanya'nin baskenti nedir?")
     TRY: Ask a question not in the knowledge base.

  3. EKLE: CLIChatbot.run() icine 'temizle' / 'clear' komutu ekle
     (self.history = [] ile gecmisi temizlesin).
     ADD: Add a 'clear' command inside CLIChatbot.run()
     (clears history with self.history = []).

  4. GELISTIR: Konusma gecmisini (history) LLM'e de gondererek
     cok-turlu sohbet destekle.
     IMPROVE: Send conversation history to LLM for multi-turn support.

  Referans / Reference:
    app.py              -> Streamlit versiyonu / Streamlit version
    src/retrieval.py    -> find_relevant_chunks()
    src/llm.py          -> generate_answer()
""")


if __name__ == "__main__":
    main()
