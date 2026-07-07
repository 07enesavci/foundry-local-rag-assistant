# Hafta 1: RAG Temelleri / Week 1: RAG Foundations

## RAG Nedir? / What is RAG?

**TR:** RAG (Retrieval-Augmented Generation), bir yapay zeka tasarım desenidir.
Büyük dil modeli (LLM) cevap üretmeden önce ilgili belgeleri **getirir**,
prompt'u bu bilgiyle **zenginleştirir**, ardından cevabı **üretir**.

**EN:** RAG (Retrieval-Augmented Generation) is an AI design pattern.
Before generating an answer, the LLM **retrieves** relevant documents,
**augments** the prompt with this information, then **generates** the answer.

```
KULLANICI SORUSU / USER QUESTION
         |
   [1. RETRIEVE]  -> Vektör araması / Vector search -> Top-3 chunk
         |
   [2. AUGMENT]   -> Prompt = Soru + Bağlam / Question + Context
         |
   [3. GENERATE]  -> LLM cevap üretir / LLM generates answer
         |
   KAYNAKLARA DAYALI CEVAP / SOURCE-GROUNDED ANSWER
```

---

## Neden RAG? / Why RAG?

| Sorun / Problem | RAG Çözümü / RAG Solution |
|-----------------|--------------------------|
| LLM yanlış bilgi üretir (hallucination) | Cevap gerçek belgelere dayanır |
| LLM güncel bilgiye sahip değil | Yeni belge eklemek yeterli |
| Özel/gizli verilerle çalışmak zor | Veri buluta gönderilmez |
| Kaynak gösterilemiyor | Her cevap kaynakla gelir |

---

## Microsoft Foundry Local Nedir? / What is Foundry Local?

**TR:** Foundry Local, LLM'leri tamamen cihaz üzerinde çalıştıran bir Microsoft çözümüdür.
Bulut hesabı, GPU veya internet bağlantısı gerekmez (ilk model indirmesi hariç).

**EN:** Foundry Local is a Microsoft solution that runs LLMs entirely on-device.
No cloud account, GPU, or internet connection is needed (except for initial model download).

**Desteklenen Modeller / Supported Models:**
- `phi-3.5-mini` — Sohbet / Chat (3.8B parametre / parameters)
- `qwen3-embedding-0.6b` — Embedding (0.6B parametre / parameters)

**Avantajlar / Advantages:**
- Internet gerekmez (çıkarım için) / No internet needed (for inference)
- Veri gizliliği / Data privacy
- Ücretsiz kullanım / Free to use
- CPU'da çalışır / Runs on CPU

---

## Kurulum / Installation

```bash
# 1. Foundry Local Runtime
winget install Microsoft.FoundryLocal   # Windows

# 2. Python SDK
pip install foundry-local-sdk

# 3. Doğrulama / Verify
python exercises/week1/01_hello_foundry.py
```

---

## Python SDK Kullanımı / Python SDK Usage

```python
from foundry_local_sdk import FoundryLocalManager, Configuration

# SDK'yı başlat / Initialize SDK
config = Configuration(app_name="my-app")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Modeli al ve yükle / Get and load model
model = manager.catalog.get_model("phi-3.5-mini")
model.download()   # İlk seferinde indirir / Downloads on first run
model.load()       # RAM'e yükler / Loads to RAM

# Sohbet istemcisi / Chat client
client = model.get_chat_client()
messages = [{"role": "user", "content": "Merhaba!"}]
response = client.complete_chat(messages)
print(response.choices[0].message.content)
```

---

## Proje Yapısı / Project Structure

```
foundry-local-rag/
├── app.py              # Streamlit web arayüzü / Streamlit web interface
├── main.py             # CLI giriş noktası / CLI entry point
├── requirements.txt    # Bağımlılıklar / Dependencies
├── src/
│   ├── database.py     # SQLite: chunk ekle/sorgula / SQLite: add/query chunks
│   ├── ingest.py       # Belgeleri oku ve embed et / Read docs and embed
│   ├── retrieval.py    # Cosine similarity ile ara / Search via cosine similarity
│   ├── llm.py          # LLM'den cevap al / Get answer from LLM
│   └── foundry_client.py  # SDK sarmalayıcı / SDK wrapper
├── docs/               # Bilgi tabanı belgeleri / Knowledge base documents
└── exercises/          # Öğrenci egzersizleri / Student exercises
```

**Tek sorumluluk ilkesi / Single responsibility principle:**
Her dosya tek bir işi yapar. Bu sayede kod okunabilir ve test edilebilir olur.

---

## Egzersizler / Exercises

| Dosya | Konu | Süre |
|-------|------|------|
| `exercises/week1/01_hello_foundry.py` | Foundry Local bağlantısı | 15 dk |
| `exercises/week1/02_rag_roleplay.py`  | RAG'ı elle simüle et    | 20 dk |
| `exercises/week1/03_project_structure.py` | Proje yapısını incele | 10 dk |

---

## Hafta 1 Kontrol Listesi / Week 1 Checklist

- [ ] Foundry Local kuruldu / Foundry Local installed
- [ ] `pip install foundry-local-sdk` çalıştırıldı / run
- [ ] `01_hello_foundry.py` başarıyla çalıştı / completed successfully
- [ ] RAG'ın 3 adımını açıklayabiliyorum / I can explain RAG's 3 steps
- [ ] Python modül importlarını anlıyorum / I understand Python module imports

---

## Hafta 1 Özet Soruları / Week 1 Review Questions

1. RAG'ın 3 adımını Türkçe açıkla.
2. Foundry Local'in bulut tabanlı LLM'lerden farkı nedir?
3. `if __name__ == "__main__":` neden kullanılır?
4. `src/retrieval.py` hangi sorunu çözer?
5. Bir LLM neden "hallucination" yapabilir?
