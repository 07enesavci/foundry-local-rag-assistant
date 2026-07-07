"""
Hafta 4, Egzersiz 1: LLM Isitmasi / Week 4, Exercise 1: LLM Warmup
====================================================================
phi-3.5-mini modelini yukle ve farkli system prompt stratejilerini karsilastir.
Load phi-3.5-mini and compare different system prompt strategies.

Foundry Local GEREKTIRIR / Requires Foundry Local (phi-3.5-mini)
Calisma suresi / Runtime: ~2-4 dakika (model yukleme dahil)
"""

import time

# =============================================================================
# ADIM 1: FOUNDRY CHAT CLIENT
# =============================================================================

def get_chat_client():
    print("[Foundry] Chat modeli yukleniyor / Loading chat model: phi-3.5-mini")
    print("[Foundry] Ilk yuklemede birkaç dakika surebilir / First load may take a few minutes...")

    from foundry_local_sdk import FoundryLocalManager, Configuration
    config = Configuration(app_name="rag-exercise-w4")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    model = manager.catalog.get_model("phi-3.5-mini")
    model.download()
    model.load()
    print("[Foundry] Hazir / Ready\n")
    return model.get_chat_client()


# =============================================================================
# ADIM 2: TEMEL SOHBET / BASIC CHAT CALL
# =============================================================================

def chat(client, messages: list[dict]) -> tuple[str, float]:
    """Mesaj listesini gonder, cevap ve sure dondur. / Send messages, return reply and duration."""
    t0 = time.time()
    response = client.complete_chat(messages)
    elapsed = time.time() - t0
    return response.choices[0].message.content, elapsed


# =============================================================================
# ADIM 3: UC FARKLI PROMPT STRATEJISI / THREE PROMPT STRATEGIES
# =============================================================================

QUESTION = "Python ogrenmeye baslayan biri icin en onemli 3 ipucu nedir? / What are the 3 most important tips for a Python beginner?"

STRATEGIES = [
    {
        "name": "A) Sistem promptsuz / No System Prompt",
        "desc": "Sadece kullanici sorusu. / Just the user question.",
        "messages": [
            {"role": "user", "content": QUESTION},
        ],
    },
    {
        "name": "B) Rol tanimi ile / With Role Definition",
        "desc": "Model ogretmen rolune giriyor. / Model takes on a teacher role.",
        "messages": [
            {
                "role": "system",
                "content": "Sen deneyimli bir Python ogretmenisin. Cevaplarini maddeler halinde, kisa ve net ver. Maksimum 150 kelime. / You are an experienced Python teacher. Give concise, bulleted answers. Max 150 words.",
            },
            {"role": "user", "content": QUESTION},
        ],
    },
    {
        "name": "C) RAG stili / RAG Style",
        "desc": "Sadece verilen baglami kullan. / Use only the provided context.",
        "messages": [
            {
                "role": "system",
                "content": (
                    "Asagidaki baglamdaki bilgileri kullanarak soruyu cevapla. "
                    "Baglamda bilgi yoksa 'Bu bilgi baglam icinde yer almamaktadir.' de. "
                    "/ Answer using ONLY the context below. "
                    "If information is not in the context, say 'That information is not in the provided context.'"
                ),
            },
            {
                "role": "user",
                "content": (
                    "Bagiam / Context:\n"
                    "Python, okunabilirlik odakli tasarlanmis yorumlamali bir dildir. "
                    "Dinamik tiplidir. Standart kutuphanesi cok zengindir. "
                    "Pep8, kodun nasil yazilacagini belirleyen stil kilavuzudur.\n\n"
                    f"Soru / Question: {QUESTION}"
                ),
            },
        ],
    },
]


def compare_strategies(client) -> None:
    print("\n" + "=" * 60)
    print(f"Soru / Question: {QUESTION}")
    print("=" * 60)

    for strategy in STRATEGIES:
        print(f"\n{'='*60}")
        print(f"STRATEJI / STRATEGY: {strategy['name']}")
        print(f"Aciklama / Desc: {strategy['desc']}")
        print("-" * 60)

        reply, elapsed = chat(client, strategy["messages"])
        word_count = len(reply.split())

        print(f"Cevap / Answer:\n{reply}")
        print(f"\n[Meta] Kelime / Words: {word_count}  |  Sure / Time: {elapsed:.1f}s")


# =============================================================================
# ADIM 4: COK TURLU SOHBET / MULTI-TURN CONVERSATION
# =============================================================================

def multi_turn_demo(client) -> None:
    print("\n" + "=" * 60)
    print("COK TURLU SOHBET DEMO / MULTI-TURN CONVERSATION DEMO")
    print("=" * 60)
    print("(Model onceki turlari hatirlayabilir / Model can remember previous turns)\n")

    conversation = [
        {"role": "system", "content": "Sen yardimci bir AI asistanisin. / You are a helpful AI assistant."},
    ]

    turns = [
        "Bana Pythonun iki avantajini soyle. / Tell me two advantages of Python.",
        "Peki bir dezavantaji var mi? / Is there a disadvantage?",
        "Ozet yapar misin? / Can you summarize?",
    ]

    for i, user_msg in enumerate(turns, 1):
        conversation.append({"role": "user", "content": user_msg})
        reply, elapsed = chat(client, conversation)
        conversation.append({"role": "assistant", "content": reply})

        print(f"[Tur/Turn {i}] Kullanici/User: {user_msg}")
        print(f"[Tur/Turn {i}] Model: {reply[:200]}{'...' if len(reply) > 200 else ''}")
        print(f"             ({elapsed:.1f}s)\n")


def main():
    print("=" * 60)
    print("HAFTA 4 - EGZERSIZ 1: LLM Isitmasi / LLM Warmup")
    print("=" * 60)

    client = get_chat_client()
    compare_strategies(client)
    multi_turn_demo(client)

    print("\n" + "=" * 60)
    print("OZET / SUMMARY")
    print("=" * 60)
    print("""
  Strateji     | Sonuc
  -------------|--------------------------------------------------
  A) Promptsuz | Uzun, genel, daginik cevap
  B) Rol       | Kisa, yapili, odakli cevap
  C) RAG stili | Sadece verilen bilgiyi kullanir -- HALLUCINASYON YOK

  RAG projemizde C) stratejisini kullaniyoruz.
  In our RAG project we use strategy C).
""")

    # -----------------------------------------------------------------
    # GOREV / TASK
    # -----------------------------------------------------------------
    print("GOREV / TASK " + "=" * 46)
    print("""
  1. DEGISTIR: System prompt'u Turkce ogretmen olarak yeniden yaz.
     CHANGE: Rewrite the system prompt as a Turkish teacher.

  2. EKLE: STRATEGIES listesine D) kodunu kendi yazdığın sistem promptuyla ekle.
     ADD: Add strategy D) with a system prompt you wrote yourself.

  3. GOZLEMLE: Model bağlam disindaki soruya C) stratejisinde nasil yanitliyor?
     OBSERVE: How does the model respond to off-context questions in strategy C)?

  Referans: src/llm.py -> generate_answer()
  Sonraki / Next: 02_rag_pipeline.py
""")


if __name__ == "__main__":
    main()
