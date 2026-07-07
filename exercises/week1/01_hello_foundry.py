"""
HAFTA 1 - EGZERSİZ 1: Foundry Local'e Merhaba!
WEEK 1  - EXERCISE 1: Hello Foundry Local!

Bu script Microsoft Foundry Local SDK'yı kullanarak
yerel bir LLM ile ilk bağlantını kurar.

This script uses Microsoft Foundry Local SDK to
make your first connection with a local LLM.
"""

import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from foundry_local_sdk import FoundryLocalManager, Configuration

# ── Türkçe Açıklama ─────────────────────────────────────────────────────────
# Configuration: SDK'ya uygulama adımızı söylüyoruz.
# Foundry Local bu ismi model önbellek klasörü için kullanır.
# ── English Explanation ──────────────────────────────────────────────────────
# Configuration: We tell the SDK our application name.
# Foundry Local uses this as the model cache folder name.

MODEL = "phi-3.5-mini"


def run_hello_foundry():
    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — Hello Foundry Local!")
    print("=" * 60)

    # SDK'yı başlat / Initialize the SDK
    print("\n[1/4] SDK başlatılıyor / Initializing SDK...")
    config = Configuration(app_name="foundry-rag")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    print("      ✓ SDK hazır / SDK ready")

    # Modeli yükle / Load the model
    print(f"\n[2/4] Model yükleniyor: {MODEL}")
    print("      (İlk kez indirme gerekebilir / First run may download)")
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    print(f"      ✓ {MODEL} yüklendi / loaded")

    # Sohbet istemcisi oluştur / Create chat client
    print("\n[3/4] Sohbet istemcisi oluşturuluyor / Creating chat client...")
    client = model.get_chat_client()
    print("      ✓ İstemci hazır / Client ready")

    # İlk soruyu sor / Ask the first question
    prompt = "Merhaba! Kendini tek cümleyle tanıt. / Hello! Introduce yourself in one sentence."
    print(f"\n[4/4] Soru soruluyor / Asking question:")
    print(f"      >> {prompt}")
    print()

    messages = [{"role": "user", "content": prompt}]
    response = client.complete_chat(messages)
    answer = response.choices[0].message.content

    print("─" * 60)
    print("MODEL CEVABI / MODEL ANSWER:")
    print(answer)
    print("─" * 60)

    print("\n✅ Tebrikler! İlk yerel LLM çağrısını yaptın.")
    print("✅ Congratulations! You made your first local LLM call.")


# ── GÖREV / TASK ─────────────────────────────────────────────────────────────
# TR: Aşağıdaki soruyu kendi sorunla değiştir ve tekrar çalıştır.
#     Model ne zaman iyi cevap veriyor, ne zaman yanlış?
# EN: Replace the prompt below with your own question and re-run.
#     When does the model give good answers, when does it fail?
# ─────────────────────────────────────────────────────────────────────────────
MY_QUESTION = "What is the capital of Turkey?"  # <-- DEĞİŞTİR / CHANGE THIS


if __name__ == "__main__":
    run_hello_foundry()
    print("\n--- GÖREV / TASK ---")
    print(f"Sorum / My question: {MY_QUESTION}")
    # Buraya kendi çağrını yaz / Write your own call here
