"""
HAFTA 2 - EGZERSIZ 4: Prompt Engineering
WEEK 2  - EXERCISE 4: Prompt Engineering

TR: Ayni soruya 3 farkli prompt dene, cevaplari karsilastir.
EN: Try 3 different prompts for the same question, compare answers.
"""

import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from foundry_local_sdk import FoundryLocalManager, Configuration

MODEL = "phi-3.5-mini"
QUESTION = "What is machine learning?"


def get_chat_client():
    if FoundryLocalManager.instance is None:
        config = Configuration(app_name="foundry-rag")
        FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    return model.get_chat_client()


# ── 3 Farkli Prompt Stratejisi / 3 Different Prompt Strategies ──────────────
PROMPTS = [
    {
        "name": "1) Sadece Soru / Just a Question (No System Prompt)",
        "system": None,
        "user": QUESTION,
        "beklenti": "Model kendi bilgisinden cevap verir, uzun ve genel / Model answers from own knowledge, long and general"
    },
    {
        "name": "2) Sistem Promptu Ekle / Add System Prompt",
        "system": "You are a teacher explaining to a 10-year-old. Use simple words and one example.",
        "user": QUESTION,
        "beklenti": "Model cocuk diline uyar, kisa ve basit / Model adapts to child language, short and simple"
    },
    {
        "name": "3) RAG Stili / RAG-Style (Context + Instruction)",
        "system": (
            "Answer ONLY using the context below. "
            "If the answer is not in the context, say 'I don't know'.\n\n"
            "CONTEXT:\nMachine learning is a subset of AI where computers learn patterns from data "
            "without being explicitly programmed. It uses algorithms to find patterns."
        ),
        "user": QUESTION,
        "beklenti": "Model SADECE baglami kullanir, disaridan bilgi katmaz / Model uses ONLY context, adds no outside knowledge"
    },
]


def ask(client, system, user: str) -> str:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": user})
    resp = client.complete_chat(messages)
    return resp.choices[0].message.content


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 -- Prompt Engineering Deneyleri / Experiments")
    print("=" * 60)
    print(f"\n  Soru / Question: '{QUESTION}'")
    print("  Ayni soru 3 farkli prompt ile test edilecek.")
    print("  Same question will be tested with 3 different prompts.\n")

    client = get_chat_client()
    results = []

    for i, prompt_config in enumerate(PROMPTS):
        print(f"\n{'='*60}")
        print(f"  {prompt_config['name']}")
        print(f"  Beklenti / Expected: {prompt_config['beklenti']}")
        if prompt_config["system"]:
            print(f"\n  SYSTEM: {prompt_config['system'][:100]}...")
        print(f"  USER: {prompt_config['user']}")
        print(f"{'-'*60}")
        print("  Cevap bekleniyor / Waiting for answer...")
        answer = ask(client, prompt_config["system"], prompt_config["user"])
        print(f"\n  CEVAP / ANSWER:\n  {answer}")
        results.append({"prompt": prompt_config["name"], "answer": answer})

    print(f"\n{'='*60}")
    print("  KARSILASTIRMA / COMPARISON")
    print(f"{'='*60}")
    for r in results:
        word_count = len(r["answer"].split())
        print(f"\n  {r['prompt']}")
        print(f"  Kelime sayisi / Word count: {word_count}")
        print(f"  Ilk 80 karakter / First 80 chars: {r['answer'][:80]}...")

    print("\nOK Prompt engineering deneyleri tamamlandi / Experiments complete!")

    # ── GOREV / TASK ──────────────────────────────────────────────────────────
    # TR: app.py icindeki system prompt'u bul (src/llm.py).
    #     Onu degistir ve RAG chatbot'un cevabinin nasil degistigini gozlemle.
    # EN: Find the system prompt in app.py (src/llm.py).
    #     Change it and observe how the RAG chatbot's answers change.
