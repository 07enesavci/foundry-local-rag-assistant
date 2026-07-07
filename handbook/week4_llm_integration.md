# Hafta 4: LLM Integration & RAG Pipeline / Week 4: LLM Integration & RAG Pipeline

> **TR:** Bu bölümde Foundry Local chat modelini entegre ediyoruz ve tüm RAG pipeline'ını birleştiriyoruz.
> **EN:** In this section we integrate the Foundry Local chat model and assemble the full RAG pipeline.

---

## 1. LLM Entegrasyonu / LLM Integration

### Chat Modeli vs Embedding Modeli / Chat vs Embedding Model

| Özellik | Chat (phi-3.5-mini) | Embedding (qwen3-0.6b) |
|---|---|---|
| Girdi | Mesaj listesi `[{role, content}]` | Tek metin string |
| Çıktı | Metin cevap | Float vektör `[0.82, ...]` |
| Amaç | Cevap üretmek | Anlam temsili |
| Boyut | 3.8B parametre | 0.6B parametre |
| API | `complete_chat(messages)` | `generate_embedding(text)` |

### Chat Client Kurulumu / Chat Client Setup

```python
from foundry_local_sdk import FoundryLocalManager, Configuration

config = Configuration(app_name="my-rag-app")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

model = manager.catalog.get_model("phi-3.5-mini")
model.download()   # İlk seferde indirir / Downloads on first run
model.load()       # RAM'e yükler / Loads into RAM
chat_client = model.get_chat_client()
```

### Mesaj Formatı / Message Format

OpenAI Chat Completions API standardı:

```python
messages = [
    {
        "role": "system",    # Model rolü ve kurallar / Model role and rules
        "content": "Sen yardımcı bir asistansın."
    },
    {
        "role": "user",      # Kullanıcı sorusu / User question
        "content": "Python nedir?"
    },
    # Çok turlu sohbet için geçmiş / For multi-turn conversation:
    {
        "role": "assistant", # Önceki model cevabı / Previous model reply
        "content": "Python yorumlamalı bir programlama dilidir."
    },
    {
        "role": "user",
        "content": "Avantajları nelerdir?"
    }
]

response = chat_client.complete_chat(messages)
answer   = response.choices[0].message.content
```

---

## 2. Prompt Engineering — RAG için / Prompt Engineering for RAG

### 3 Temel Strateji / 3 Basic Strategies

**A) Promptsuz / No System Prompt**
```python
messages = [{"role": "user", "content": question}]
# Sonuç: Uzun, genel, bağlamsız cevap
# Result: Long, generic, context-free answer
```

**B) Rol Tanımlı / Role-Defined**
```python
messages = [
    {"role": "system", "content": "Kısa ve net cevap ver. Uzman gibi konuş."},
    {"role": "user",   "content": question}
]
# Sonuç: Daha odaklı, kısa cevap
# Result: More focused, shorter answer
```

**C) RAG Stili — Projemizin Yöntemi / RAG Style — Our Project's Method**
```python
messages = [
    {
        "role": "system",
        "content": (
            "Answer using ONLY the provided context. "
            "If not found, say 'I don't have that information.' "
            "Always cite the source document."
        )
    },
    {
        "role": "user",
        "content": f"Context:\n{context}\n\nQuestion: {question}"
    }
]
# Sonuç: Kaynağa dayalı, hallucination yok
# Result: Source-grounded, no hallucination
```

### Kaynak Gösterimi / Source Citation

Context bloğuna kaynak başlığı ekle, system prompt'a talimat ekle:

```python
context = "\n\n---\n\n".join(
    f"[Source: {c['source']}]\n{c['content']}"
    for c in chunks
)

system = (
    "Answer using ONLY the context. "
    "Begin your answer with 'According to [source name]...'"
)
```

---

## 3. Tam RAG Pipeline / Full RAG Pipeline

### Bileşenler Arası İlişki / Component Relationships

```
┌─────────────────────────────────────────────┐
│              RAG Pipeline                    │
│                                             │
│  [Ingest Phase — bir kez / once]            │
│  docs/*.txt → chunk → embed → SQLite        │
│                                             │
│  [Query Phase — her soru için / per query]  │
│  question                                   │
│      ↓ emb_client.generate_embedding()      │
│  query_vec                                  │
│      ↓ find_top_chunks()                    │
│  top_k chunks  [{source, content, score}]   │
│      ↓ format_context()                     │
│  context string                             │
│      ↓ chat_client.complete_chat()          │
│  answer + source citations                  │
└─────────────────────────────────────────────┘
```

### `src/` Klasörü ile Eşleşme / Mapping to `src/` Folder

| Pipeline Adımı | Egzersiz | Referans (`src/`) |
|---|---|---|
| Chunking | `week3/01_document_chunker.py` | `src/ingest.py::split_into_chunks()` |
| Embed + Store | `week3/02_embed_and_store.py` | `src/ingest.py::ingest_documents()` |
| Retrieval | `week3/03_retrieval_function.py` | `src/retrieval.py::find_relevant_chunks()` |
| LLM Setup | `week4/01_llm_warmup.py` | `src/foundry_client.py::get_chat_client()` |
| Full Pipeline | `week4/02_rag_pipeline.py` | `src/llm.py::generate_answer()` |
| Chat Interface | `week4/03_cli_chatbot.py` | `app.py` (Streamlit) |

---

## 4. CLI vs Streamlit Arayüz / CLI vs Streamlit Interface

### CLI Chatbot (`exercises/week4/03_cli_chatbot.py`)

```python
while True:
    question = input("Soru > ").strip()
    if question.lower() in ("exit", "cik"):
        break
    chunks = find_top_chunks(embed(question), db)
    answer = generate(question, chunks)
    print(f"Cevap: {answer}")
    for c in chunks:
        print(f"  - {c['source']} (skor: {c['score']:.3f})")
```

**Avantajlar:** Hafif, hızlı, betik ile otomatize edilebilir, debug kolay

### Streamlit UI (`app.py`)

```python
if question := st.chat_input("Ask a question..."):
    with st.chat_message("assistant"):
        chunks = find_relevant_chunks(emb_client, question)
        answer = generate_answer(chat_client, question, chunks)
        st.markdown(answer)
        with st.expander("Sources"):
            for c in chunks:
                st.markdown(f"**{c['source']}** — {c['score']:.0%}")
```

**Avantajlar:** Görsel, kullanıcı dostu, deployment hazır, sohbet geçmişi

---

## Hafta 4 Kontrol Listesi / Week 4 Checklist

- [ ] `01_llm_warmup.py` — phi-3.5-mini yüklendi ve 3 strateji denendi
- [ ] A/B/C prompt stratejileri arasındaki farkı gözlemledim
- [ ] `02_rag_pipeline.py` — tam pipeline çalıştırıldı
- [ ] Bilinmeyen soru testi — model "bilmiyorum" dedi
- [ ] `03_cli_chatbot.py` — soru-cevap döngüsü çalıştırıldı
- [ ] Kaynak gösteriminin neden önemli olduğunu açıklayabilirim
- [ ] `src/llm.py` ve `app.py` kaynak kodlarını karşılaştırdım

## Hafta 4 Tekrar Soruları / Week 4 Review Questions

1. System prompt olmadan RAG yapılabilir mi? Ne fark eder?
2. `response.choices[0].message.content` yerine `response.choices[1]` yazsan ne olur?
3. top_k=1 ile top_k=5 arasındaki fark nedir? Her biri ne zaman kullanılır?
4. CLI chatbot'u multi-turn yapmak için ne değiştirirsin?
5. `generate_answer()` fonksiyonu `context_chunks` boş gelirse ne döndürür?
