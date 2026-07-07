"""Hafta 1-6 interaktif ogrenme modulu / Week 1-6 interactive learning module"""
import streamlit as st

st.set_page_config(page_title="Learn | RAG Platform", page_icon="📖", layout="wide")

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.page-header {
    background: linear-gradient(135deg, #107c10 0%, #0a5c0a 100%);
    border-radius: 14px;
    padding: 28px 36px;
    color: white;
    margin-bottom: 28px;
}
.page-header h2 { margin: 0 0 6px 0; font-size: 1.8rem; font-weight: 700; }
.page-header p  { margin: 0; opacity: 0.85; font-size: 1rem; }

.concept-card {
    background: white;
    border: 1px solid #e8e8e8;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.concept-card h4 { color: #107c10; margin: 0 0 10px 0; font-size: 1.05rem; }

.step-box {
    border-left: 3px solid #0078d4;
    background: #f0f7ff;
    padding: 10px 16px;
    border-radius: 0 8px 8px 0;
    margin: 8px 0;
    font-size: 0.95rem;
}
.step-num {
    display: inline-block;
    background: #0078d4;
    color: white;
    border-radius: 50%;
    width: 24px; height: 24px;
    text-align: center; line-height: 24px;
    font-size: 0.8rem; font-weight: 700;
    margin-right: 10px;
}

.pro-tip {
    background: #fff8e1;
    border: 1px solid #ffc107;
    border-radius: 8px;
    padding: 12px 16px;
    font-size: 0.9rem;
    margin-top: 12px;
}
.ex-badge {
    display: inline-block;
    background: #8764b8;
    color: white;
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-right: 6px;
}
.week-tag {
    display: inline-block;
    border-radius: 20px;
    padding: 3px 14px;
    font-size: 0.8rem;
    font-weight: 700;
    margin-bottom: 4px;
}
.done-check { color: #107c10; font-size: 1.1rem; margin-right: 6px; }
</style>
""", unsafe_allow_html=True)

# ── Dil / Lang ────────────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

c1, c2 = st.columns([9, 1])
with c2:
    if st.button("🇬🇧 EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

# ── Header ────────────────────────────────────────────────────────────────────
if TR:
    st.markdown("""<div class="page-header">
        <h2>📖 Öğrenme Modülü</h2>
        <p>Kavramları öğren → Canlı demo izle → Egzersiz yap → Quiz'e hazırlan</p>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="page-header">
        <h2>📖 Learning Module</h2>
        <p>Learn the concept → See a live demo → Do the exercise → Prepare for quiz</p>
    </div>""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
w1, w2, w3, w4, w5, w6 = st.tabs([
    "📅 Hafta 1 — RAG & Foundry Local"       if TR else "📅 Week 1 — RAG & Foundry Local",
    "📅 Hafta 2 — Embedding & SQLite"         if TR else "📅 Week 2 — Embedding & SQLite",
    "📅 Hafta 3 — Ingest & Retrieval"         if TR else "📅 Week 3 — Ingest & Retrieval",
    "📅 Hafta 4 — LLM & RAG Pipeline"         if TR else "📅 Week 4 — LLM & RAG Pipeline",
    "🧪 Hafta 5 — Testing & Evaluation"       if TR else "🧪 Week 5 — Testing & Evaluation",
    "📋 Hafta 6 — Dokümantasyon"              if TR else "📋 Week 6 — Documentation",
])

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 1 / WEEK 1
# ═══════════════════════════════════════════════════════════════════════════════
with w1:
    st.markdown(f'<span class="week-tag" style="background:#e8f4fd;color:#0078d4">{"HAFTA 1 / WEEK 1" if TR else "WEEK 1"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1 ────────────────────────────────────────────────────────────────
    with st.expander("🔍  RAG — Retrieval-Augmented Generation", expanded=True):
        col_left, col_right = st.columns([3, 2])

        with col_left:
            if TR:
                st.markdown("""
**RAG**, bir yapay zeka tasarım desenidir. LLM'ler bazen yanlış bilgi üretir
(**hallucination**). RAG bu sorunu kendi bilgi tabanından cevap üreterek çözer.
                """)
            else:
                st.markdown("""
**RAG** is an AI design pattern. LLMs sometimes produce wrong information
(**hallucination**). RAG solves this by grounding answers in a real knowledge base.
                """)

            st.markdown(f"""
<div class="step-box"><span class="step-num">1</span>
{'<b>Retrieve</b> — Soruyla alakalı belgeleri vektör aramasıyla bul' if TR else '<b>Retrieve</b> — Find relevant documents via vector search'}</div>
<div class="step-box"><span class="step-num">2</span>
{'<b>Augment</b> — Belgeleri soruyla birleştir (prompt oluştur)' if TR else '<b>Augment</b> — Combine documents with the question (build prompt)'}</div>
<div class="step-box"><span class="step-num">3</span>
{'<b>Generate</b> — LLM bu bağlamı kullanarak doğru cevap üretir' if TR else '<b>Generate</b> — LLM uses this context to produce an accurate answer'}</div>
            """, unsafe_allow_html=True)

            tip_tr = "RAG, LLM'i daha akıllı yapmaz — daha bilgili yapar. Fark önemli!"
            tip_en = "RAG doesn't make the LLM smarter — it makes it more informed. The difference matters!"
            st.markdown(f'<div class="pro-tip">💡 {tip_tr if TR else tip_en}</div>', unsafe_allow_html=True)

        with col_right:
            st.code("""
# Gerçek projemizdeki RAG akışı
# Real RAG flow in our project

# 1. Retrieve
chunks = find_relevant_chunks(
    emb_client, query, top_k=3
)

# 2+3. Augment & Generate
answer = generate_answer(
    chat_client, query, chunks
)
# (augment otomatik olur /
#  augment happens inside)
            """, language="python")

        ex_desc1 = "RAG'ı LLM olmadan elle simüle et" if TR else "Simulate RAG manually without an LLM"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week1/02_rag_roleplay.py` — {ex_desc1}', unsafe_allow_html=True)

    # ── Konu 2 ────────────────────────────────────────────────────────────────
    with st.expander("🖥️  Microsoft Foundry Local"):
        col_l, col_r = st.columns(2)
        with col_l:
            if TR:
                st.markdown("#### ✅ Avantajlar")
                for item in ["İnternet gerekmez (çıkarım için)", "GPU zorunlu değil — CPU'da çalışır", "Veri gizliliği — veri buluta gitmiyor", "Ücretsiz kullanım"]:
                    st.markdown(f"- {item}")
            else:
                st.markdown("#### ✅ Advantages")
                for item in ["No internet needed (for inference)", "No GPU required — runs on CPU", "Data privacy — no data to the cloud", "Free to use"]:
                    st.markdown(f"- {item}")

        with col_r:
            if TR:
                st.markdown("#### ⚠️ Dezavantajlar")
                for item in ["İlk indirme ~3 GB disk gerektirir", "Büyük bulut modellerine kıyasla yavaş", "Sınırlı model çeşidi"]:
                    st.markdown(f"- {item}")
            else:
                st.markdown("#### ⚠️ Disadvantages")
                for item in ["First download requires ~3 GB disk", "Slower than large cloud models", "Limited model variety"]:
                    st.markdown(f"- {item}")

        st.code("""
from foundry_local_sdk import FoundryLocalManager, Configuration

config = Configuration(app_name="my-app")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

model = manager.catalog.get_model("phi-3.5-mini")
model.download()          # 1. kez indirir / downloads once
model.load()              # RAM'e yükler / loads to RAM
client = model.get_chat_client()

response = client.complete_chat([
    {"role": "user", "content": "Merhaba!"}
])
print(response.choices[0].message.content)
        """, language="python")
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week1/01_hello_foundry.py`', unsafe_allow_html=True)

    # ── Konu 3 ────────────────────────────────────────────────────────────────
    with st.expander("🐍  Python Proje Yapısı / Project Structure"):
        col_tree, col_exp = st.columns([1, 1])
        with col_tree:
            st.code("""
foundry-local-rag/
├── app.py               # Web UI
├── main.py              # CLI
├── src/
│   ├── database.py      # SQLite
│   ├── ingest.py        # Chunk & Embed
│   ├── retrieval.py     # Vector Search
│   ├── llm.py           # LLM Call
│   └── foundry_client.py# SDK Wrapper
├── exercises/           # Bu egzersizler
├── handbook/            # El kitabı
└── tests/               # Quiz dosyaları
            """, language="text")
        with col_exp:
            if TR:
                st.markdown("""
**Neden bu yapı?**

Her dosya **tek bir iş** yapar:
- `database.py` → sadece SQLite
- `retrieval.py` → sadece arama
- `llm.py` → sadece LLM çağrısı

Bu **tek sorumluluk ilkesi** kodun okunabilir,
test edilebilir ve değiştirilebilir olmasını sağlar.
                """)
            else:
                st.markdown("""
**Why this structure?**

Each file does **one job**:
- `database.py` → only SQLite
- `retrieval.py` → only search
- `llm.py` → only LLM call

This **single responsibility principle** keeps
code readable, testable, and changeable.
                """)
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week1/03_project_structure.py`', unsafe_allow_html=True)

    # Hafta 1 checklist
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 1 Kontrol Listesi' if TR else '📋 Week 1 Checklist'}")
        checks = [
            ("Foundry Local kuruldu / installed", "ck1_1"),
            ("01_hello_foundry.py çalıştırıldı / run", "ck1_2"),
            ("RAG roleplay egzersizi tamamlandı / done", "ck1_3"),
            ("RAG'ın 3 adımını açıklayabiliyorum", "ck1_4"),
            ("Proje yapısı incelendi / explored", "ck1_5"),
        ]
        done = sum(1 for label, key in checks if st.checkbox(label, key=key))
        st.progress(done / len(checks))
        if done == len(checks):
            st.success("🏆 " + ("Hafta 1 tamamlandı! Quiz'e geç." if TR else "Week 1 complete! Go to Quiz."))

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 2 / WEEK 2
# ═══════════════════════════════════════════════════════════════════════════════
with w2:
    st.markdown(f'<span class="week-tag" style="background:#f3e8ff;color:#8764b8">{"HAFTA 2 / WEEK 2" if TR else "WEEK 2"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1: Embedding ─────────────────────────────────────────────────────
    with st.expander("🧮  Embedding Nedir? / What is an Embedding?", expanded=True):
        col_l, col_r = st.columns([3, 2])
        with col_l:
            if TR:
                st.markdown("""
**Embedding**, metni sayısal bir vektöre dönüştürür.
Anlamca benzer metinler → birbirine **yakın** vektörler.
Bu sayede bilgisayar anlam benzerliğini ölçebilir.
                """)
            else:
                st.markdown("""
**Embedding** converts text into a numerical vector.
Semantically similar texts → **nearby** vectors.
This lets computers measure semantic similarity.
                """)

            st.markdown("""
| Metin / Text | Vektör (basitleştirilmiş) |
|---|---|
| "Python programlama dilidir" | [0.82, 0.11, 0.34, ...] |
| "Python is a programming lang" | [0.79, 0.13, 0.31, ...] |
| "Pizza çok lezzetli" | [0.02, 0.91, 0.55, ...] |
            """)
            st.success("✓ " + ("İlk iki cümle birbirine çok yakın → Cosine ~0.98. Pizza çok uzakta!" if TR else "First two are very close → Cosine ~0.98. Pizza is far away!"))

        with col_r:
            st.code("""
# Embedding üretme / Generate embedding
resp = emb_client.generate_embedding(
    "Python is great"
)
vector = resp.data[0].embedding
# [0.82, 0.11, 0.34, 0.71, ...]
# Genellikle 512 veya 1536 boyut
# Typically 512 or 1536 dimensions

print(f"Boyut: {len(vector)}")
# Boyut: 512
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week2/01_embedding_demo.py` — {"5 cümle embed et, benzerlik matrisi gör" if TR else "Embed 5 sentences, see similarity matrix"}', unsafe_allow_html=True)

    # ── Konu 2: Cosine Similarity ─────────────────────────────────────────────
    with st.expander("📐  Cosine Similarity"):
        col_l, col_r = st.columns([2, 3])
        with col_l:
            st.latex(r"\cos(\theta) = \frac{A \cdot B}{|A| \times |B|}")
            if TR:
                data = {"Değer": ["1.0", "0.9+", "0.7+", "0.5-", "0.0", "-1.0"],
                        "Anlam": ["Tamamen aynı", "Çok benzer", "Benzer", "Alakasız", "İlgisi yok", "Zıt anlam"]}
            else:
                data = {"Value": ["1.0", "0.9+", "0.7+", "0.5-", "0.0", "-1.0"],
                        "Meaning": ["Identical", "Very similar", "Similar", "Unrelated", "No relation", "Opposite"]}
            import pandas as pd
            st.dataframe(pd.DataFrame(data), hide_index=True, use_container_width=True)

        with col_r:
            st.code("""
import math

def cosine_similarity(a, b):
    # Adım 1: Nokta çarpım / Dot product
    dot = sum(x * y for x, y in zip(a, b))

    # Adım 2: Büyüklükler / Magnitudes
    mag_a = math.sqrt(sum(x**2 for x in a))
    mag_b = math.sqrt(sum(x**2 for x in b))

    # Adım 3: Bölüm / Division
    return dot / (mag_a * mag_b)

# Test
a = [1, 0]
b = [1, 0]
print(cosine_similarity(a, b))  # 1.0 (aynı!)

a = [1, 0]
b = [0, 1]
print(cosine_similarity(a, b))  # 0.0 (dik açı)
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week2/02_cosine_similarity.py` — {"Formülü sıfırdan uygula, NumPy ile doğrula" if TR else "Apply formula from scratch, verify with NumPy"}', unsafe_allow_html=True)

    # ── Konu 3: SQLite ────────────────────────────────────────────────────────
    with st.expander("🗄️  SQLite"):
        col_l, col_r = st.columns([3, 2])
        with col_l:
            if TR:
                st.markdown("""
SQLite, **sunucu gerektirmeyen** dosya tabanlı veritabanıdır.
Python'a dahildir — `pip install` gerekmez.
Tek bir `.db` dosyasında hem metin hem embedding vektörlerini saklarız.
                """)
            else:
                st.markdown("""
SQLite is a **serverless** file-based database.
It's built into Python — no `pip install` needed.
We store both text and embedding vectors in a single `.db` file.
                """)

            st.markdown("""
| | SQLite | PostgreSQL |
|---|---|---|
| Setup | Yok / None | Sunucu gerekli |
| Dosya | Tek .db | Dizin yapısı |
| Bağlantı | 1 satır | Host+port+auth |
| Bu proje için | ✅ Ideal | ❌ Gereksiz |
            """)

        with col_r:
            st.code("""
import sqlite3, json

conn = sqlite3.connect("kb.db")

# Şema / Schema
conn.execute(\"\"\"
CREATE TABLE IF NOT EXISTS documents (
    id        INTEGER PRIMARY KEY,
    source    TEXT,
    content   TEXT,
    embedding TEXT   -- JSON vektör
)
\"\"\")

# Ekle / Insert
conn.execute(
    "INSERT INTO documents VALUES (?,?,?,?)",
    (None, "doc.txt", "Python is great",
     json.dumps([0.8, 0.2, 0.1]))
)

# Sorgula / Query
rows = conn.execute(
    "SELECT content FROM documents"
).fetchall()
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week2/03_sqlite_sandbox.py`', unsafe_allow_html=True)

    # ── Konu 4: Prompt Engineering ────────────────────────────────────────────
    with st.expander("✍️  Prompt Engineering"):
        col_l, col_r = st.columns([1, 1])
        with col_l:
            if TR:
                st.markdown("""
**3 Prompt Stratejisi:**

**1. Sadece Soru** → Uzun, genel cevap

**2. Sistem Promptu** → Model rolü üstlenir,
kısa & odaklı cevap

**3. RAG Stili** → Sadece bağlamı kullan,
kaynaklı & doğru cevap (projemizin yöntemi)
                """)
            else:
                st.markdown("""
**3 Prompt Strategies:**

**1. Just a Question** → Long, general answer

**2. System Prompt** → Model takes a role,
short & focused answer

**3. RAG Style** → Use only context,
sourced & accurate answer (our project's method)
                """)

        with col_r:
            st.code("""
# Strateji 3: RAG Stili / RAG Style
messages = [
    {
        "role": "system",
        "content": (
            "Answer ONLY using the context. "
            "If not in context, say "
            "'I don't know'."
        )
    },
    {
        "role": "user",
        "content": (
            f"Context:\\n{context}\\n\\n"
            f"Question: {question}"
        )
    }
]
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week2/04_prompt_engineering.py` — {"3 stratejiyi karşılaştır" if TR else "Compare 3 strategies"}', unsafe_allow_html=True)

    # Hafta 2 checklist
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 2 Kontrol Listesi' if TR else '📋 Week 2 Checklist'}")
        checks2 = [
            ("Embedding'in anlam benzerliğini ölçtüğünü anladım", "ck2_1"),
            ("Cosine similarity formülünü elle hesaplayabildim", "ck2_2"),
            ("SQLite sandbox tamamlandı / done", "ck2_3"),
            ("3 farklı prompt stratejisi denendi / tried", "ck2_4"),
            ("RAG pipeline'da hangi adımda embedding kullanıldığını biliyorum", "ck2_5"),
        ]
        done2 = sum(1 for label, key in checks2 if st.checkbox(label, key=key))
        st.progress(done2 / len(checks2))
        if done2 == len(checks2):
            st.success("🏆 " + ("Hafta 2 tamamlandı! Artık tam bir RAG sistemi kurabilirsin." if TR else "Week 2 complete! You can now build a full RAG system."))

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 3 / WEEK 3
# ═══════════════════════════════════════════════════════════════════════════════
with w3:
    st.markdown(f'<span class="week-tag" style="background:#fff3e0;color:#e65100">{"HAFTA 3 / WEEK 3" if TR else "WEEK 3"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1: Chunking ─────────────────────────────────────────────────────
    with st.expander("✂️  Belge Parçalama / Document Chunking", expanded=True):
        col_l, col_r = st.columns([3, 2])
        with col_l:
            if TR:
                st.markdown("""
RAG'de belgeler doğrudan saklanmaz — önce **chunk** adı verilen küçük parçalara bölünür.

**Neden parçalara bölüyoruz?**
- LLM'lerin **context window** sınırı var (~4K–128K token)
- Küçük parçalar daha **hassas retrieval** sağlar
- Alakasız bilgiyi context'e koymamak LLM'i odaklı tutar
                """)
                st.markdown("""
| Strateji | Yöntem | En İyi Ne Zaman |
|---|---|---|
| Paragraf | `\\n\\n` ile böl | Yapılandırılmış belgeler |
| Boyut (300c) | Karakter limiti | Tutarlı chunk boyutu |
| Cümle (3'er) | `.` ile böl | Kısa, net içerik |
                """)
            else:
                st.markdown("""
In RAG, documents aren't stored as-is — they're split into small **chunks** first.

**Why chunk?**
- LLMs have a **context window** limit (~4K–128K tokens)
- Smaller chunks enable more **precise retrieval**
- Keeping irrelevant info out of context keeps the LLM focused
                """)
                st.markdown("""
| Strategy | Method | Best When |
|---|---|---|
| Paragraph | Split by `\\n\\n` | Structured documents |
| Size (300c) | Character limit | Consistent chunk size |
| Sentence (3) | Split by `.` | Short, clear content |
                """)

        with col_r:
            st.code("""
def split_into_chunks(text, chunk_size=300):
    paragraphs = [
        p.strip()
        for p in text.split("\\n\\n")
        if p.strip()
    ]
    chunks, current = [], ""
    for para in paragraphs:
        if len(current) + len(para) <= chunk_size:
            current = (current + "\\n\\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            current = para
    if current:
        chunks.append(current)
    return chunks

# src/ingest.py da aynı yöntemi kullanır
# src/ingest.py uses the same approach
            """, language="python")

        ex_desc_ck = "3 farklı parçalama stratejisini karşılaştır" if TR else "Compare 3 different chunking strategies"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week3/01_document_chunker.py` — {ex_desc_ck}', unsafe_allow_html=True)

    # ── Konu 2: Embed & Store ─────────────────────────────────────────────────
    with st.expander("💾  Embed Et ve Sakla / Embed and Store"):
        col_l, col_r = st.columns([2, 3])
        with col_l:
            if TR:
                st.markdown("""
**İngest Pipeline:**

```
Belge (txt)
    ↓ split_into_chunks()
Chunk listesi
    ↓ emb_client.generate_embedding()
Vektörler [0.82, 0.11, ...]
    ↓ json.dumps() + INSERT
SQLite (chunks tablosu)
```

Her chunk için veritabanına 1 satır eklenir.
""")
            else:
                st.markdown("""
**Ingest Pipeline:**

```
Document (txt)
    ↓ split_into_chunks()
List of chunks
    ↓ emb_client.generate_embedding()
Vectors [0.82, 0.11, ...]
    ↓ json.dumps() + INSERT
SQLite (chunks table)
```

1 row per chunk is inserted into the database.
""")

        with col_r:
            st.code("""
import json, sqlite3

conn = sqlite3.connect("kb.db")
conn.execute(\"\"\"
  CREATE TABLE chunks (
    id        INTEGER PRIMARY KEY,
    source    TEXT,
    content   TEXT,
    embedding TEXT   -- JSON vektör
  )
\"\"\")

for chunk in chunks:
    resp = emb_client.generate_embedding(chunk)
    vec  = resp.data[0].embedding

    conn.execute(
        "INSERT INTO chunks VALUES (?,?,?,?)",
        (None, source, chunk, json.dumps(vec))
    )
conn.commit()

# Referans: src/ingest.py -> ingest_documents()
# Reference: src/ingest.py -> ingest_documents()
            """, language="python")

        ex_desc_es = "5 chunk'ı embed et, SQLite'a kaydet, doğrula" if TR else "Embed 5 chunks, store in SQLite, verify"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week3/02_embed_and_store.py` — {ex_desc_es}', unsafe_allow_html=True)

    # ── Konu 3: Retrieval ─────────────────────────────────────────────────────
    with st.expander("🔎  Retrieval Fonksiyonu / Retrieval Function"):
        col_l, col_r = st.columns([2, 3])
        with col_l:
            if TR:
                st.markdown("""
**Retrieval adımları:**
1. Kullanıcı sorusunu embed et → `query_vec`
2. DB'deki tüm chunk vektörlerini yükle
3. Her chunk için `cosine_similarity(query_vec, chunk_vec)` hesapla
4. Skorlara göre sırala, top-K'yı döndür

**Sonuç:** Her chunk için 0-1 arası skor, en yüksek = en alakalı
""")
            else:
                st.markdown("""
**Retrieval steps:**
1. Embed user question → `query_vec`
2. Load all chunk vectors from DB
3. Compute `cosine_similarity(query_vec, chunk_vec)` for each
4. Sort by score, return top-K

**Result:** Score 0-1 per chunk, highest = most relevant
""")

        with col_r:
            st.code("""
import json, math, sqlite3

def find_top_chunks(query_vec, db_path, top_k=3):
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT source, content, embedding FROM chunks"
    ).fetchall()
    conn.close()

    scored = []
    for source, content, emb_json in rows:
        emb = json.loads(emb_json)
        score = cosine_similarity(query_vec, emb)
        scored.append({
            "source": source,
            "content": content,
            "score": score
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]

# Referans: src/retrieval.py -> find_relevant_chunks()
            """, language="python")

        ex_desc_rt = "Cosine similarity ile top-3 retrieval fonksiyonu yaz" if TR else "Write top-3 retrieval function with cosine similarity"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week3/03_retrieval_function.py` — {ex_desc_rt}', unsafe_allow_html=True)

    # Hafta 3 checklist
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 3 Kontrol Listesi' if TR else '📋 Week 3 Checklist'}")
        checks3 = [
            ("3 farklı chunk stratejisini açıklayabilirim / I can explain 3 chunking strategies", "ck3_1"),
            ("02_embed_and_store.py tamamlandı ve DB oluşturuldu", "ck3_2"),
            ("Retrieval fonksiyonu sıfırdan yazıldı / written from scratch", "ck3_3"),
            ("Top-K sonuçları incelendi ve analiz edildi", "ck3_4"),
            ("src/ingest.py ve src/retrieval.py okundu / read", "ck3_5"),
        ]
        done3 = sum(1 for label, key in checks3 if st.checkbox(label, key=key))
        st.progress(done3 / len(checks3))
        if done3 == len(checks3):
            st.success("🏆 " + ("Hafta 3 tamamlandı! LLM entegrasyonuna hazırsın." if TR else "Week 3 complete! Ready for LLM integration."))

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 4 / WEEK 4
# ═══════════════════════════════════════════════════════════════════════════════
with w4:
    st.markdown(f'<span class="week-tag" style="background:#fce4ec;color:#c62828">{"HAFTA 4 / WEEK 4" if TR else "WEEK 4"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1: LLM Entegrasyonu ─────────────────────────────────────────────
    with st.expander("🤖  LLM Entegrasyonu / LLM Integration", expanded=True):
        col_l, col_r = st.columns([2, 3])
        with col_l:
            if TR:
                st.markdown("""
Retrieval pipeline hazır — şimdi **LLM** ekleyeceğiz.

**Chat modeli vs Embedding modeli:**
| | Chat | Embedding |
|---|---|---|
| Model | phi-3.5-mini | qwen3-0.6b |
| Giriş | Mesaj listesi | Tek metin |
| Çıkış | Metin cevap | Float vektör |
| Kullanım | Cevap üret | Benzerlik hesapla |
""")
            else:
                st.markdown("""
Retrieval pipeline is ready — now we add the **LLM**.

**Chat model vs Embedding model:**
| | Chat | Embedding |
|---|---|---|
| Model | phi-3.5-mini | qwen3-0.6b |
| Input | Message list | Single text |
| Output | Text reply | Float vector |
| Use | Generate answer | Measure similarity |
""")

        with col_r:
            st.code("""
from foundry_local_sdk import FoundryLocalManager, Configuration

config = Configuration(app_name="my-rag")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Chat modeli yukle / Load chat model
model = manager.catalog.get_model("phi-3.5-mini")
model.download()  # 1. kez / first time only
model.load()
chat_client = model.get_chat_client()

# Mesaj gonder / Send message
response = chat_client.complete_chat([
    {
        "role": "system",
        "content": "Sen yardimci bir asistansin."
    },
    {
        "role": "user",
        "content": "Python nedir?"
    }
])
print(response.choices[0].message.content)
            """, language="python")

        ex_desc_llm = "phi-3.5-mini yükle, 3 farklı system prompt karşılaştır" if TR else "Load phi-3.5-mini, compare 3 different system prompts"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week4/01_llm_warmup.py` — {ex_desc_llm}', unsafe_allow_html=True)

    # ── Konu 2: Tam RAG Pipeline ─────────────────────────────────────────────
    with st.expander("🔗  Tam RAG Pipeline / Full RAG Pipeline"):
        if TR:
            st.markdown("""
**Tüm bileşenler birleşiyor!** Hafta 1-3'te ayrı ayrı öğrendiğimiz parçalar tek pipeline'da bir araya geliyor.
""")
        else:
            st.markdown("""
**All components come together!** The pieces we learned separately in Weeks 1-3 combine into one pipeline.
""")

        st.markdown("""
```
Kullanıcı sorusu
    │
    ▼
[Embed]  query_vec = emb_client.generate_embedding(question)
    │
    ▼
[Retrieve]  chunks = find_top_chunks(query_vec, db, top_k=3)
    │
    ▼
[Augment]  context = format_chunks(chunks)
    │          prompt = system_msg + context + question
    ▼
[Generate]  answer = chat_client.complete_chat(prompt)
    │
    ▼
Cevap + Kaynak / Answer + Sources
```
""")

        st.code("""
def ask(question, emb_client, chat_client, db_path):
    # 1. Retrieve
    q_vec  = emb_client.generate_embedding(question).data[0].embedding
    chunks = find_top_chunks(q_vec, db_path, top_k=3)

    # 2. Augment
    context = "\\n---\\n".join(
        f"[{c['source']}]\\n{c['content']}" for c in chunks
    )

    # 3. Generate
    messages = [
        {"role": "system",
         "content": "Answer using ONLY the context. Cite sources."},
        {"role": "user",
         "content": f"Context:\\n{context}\\n\\nQuestion: {question}"}
    ]
    return chat_client.complete_chat(messages).choices[0].message.content

# Referans: src/llm.py -> generate_answer()
        """, language="python")

        ex_desc_pipe = "Chunk → Embed → Store → Retrieve → Generate pipeline'ını kur" if TR else "Build Chunk → Embed → Store → Retrieve → Generate pipeline"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week4/02_rag_pipeline.py` — {ex_desc_pipe}', unsafe_allow_html=True)

    # ── Konu 3: CLI Chatbot ───────────────────────────────────────────────────
    with st.expander("💬  CLI Chatbot & Source Citation"):
        col_l, col_r = st.columns([2, 3])
        with col_l:
            if TR:
                st.markdown("""
**Kaynak gösterimi neden önemli?**

RAG'ın amacı sadece cevap üretmek değil, **hangi belgeden** üretildiğini de göstermektir.

- Kullanıcı cevabın doğruluğunu doğrulayabilir
- Hallucination'dan ayırt edilebilir
- Güven artar

**System prompt'a ekle:**
> "Always cite the source document name in your answer."
""")
            else:
                st.markdown("""
**Why is source citation important?**

RAG's goal isn't just to generate answers, but to show **which document** they came from.

- User can verify the answer's accuracy
- Distinguishable from hallucination
- Builds trust

**Add to system prompt:**
> "Always cite the source document name in your answer."
""")

        with col_r:
            st.code("""
# Basit CLI dongusu / Simple CLI loop
while True:
    question = input("Soru > ").strip()

    if question.lower() in ("exit", "cik"):
        break

    # RAG pipeline
    chunks = find_top_chunks(query_vec, db, top_k=3)
    answer = generate(question, chunks)

    print(f"\\nCevap: {answer}")
    print("\\nKaynaklar / Sources:")
    for c in chunks:
        print(f"  - {c['source']} (skor: {c['score']:.3f})")
    print()

# Referans: app.py -> Streamlit versiyonu
# Reference: app.py -> Streamlit version
            """, language="python")

        ex_desc_cli = "Kaynak gösterimli tam CLI chatbot yaz" if TR else "Write a full CLI chatbot with source citation"
        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week4/03_cli_chatbot.py` — {ex_desc_cli}', unsafe_allow_html=True)

    # Hafta 4 checklist
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 4 Kontrol Listesi' if TR else '📋 Week 4 Checklist'}")
        checks4 = [
            ("phi-3.5-mini ile chat_client.complete_chat() çağırdım", "ck4_1"),
            ("System prompt'un LLM davranışını nasıl etkilediğini gördüm", "ck4_2"),
            ("02_rag_pipeline.py'da tam pipeline tamamlandı", "ck4_3"),
            ("CLI chatbot çalıştırıldı ve kaynak gösterimi test edildi", "ck4_4"),
            ("Bilinmeyen soru soruldu, modelin 'bilmiyorum' dediği görüldü", "ck4_5"),
        ]
        done4 = sum(1 for label, key in checks4 if st.checkbox(label, key=key))
        st.progress(done4 / len(checks4))
        if done4 == len(checks4):
            st.success("🏆 " + ("Hafta 4 tamamlandı! Artık çalışan bir RAG chatbotun var." if TR else "Week 4 complete! You now have a working RAG chatbot."))

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 5 / WEEK 5 — TESTING & EVALUATION
# ═══════════════════════════════════════════════════════════════════════════════
with w5:
    st.markdown(f'<span class="week-tag" style="background:#e0f2f1;color:#00796b">{"HAFTA 5 / WEEK 5" if TR else "WEEK 5"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1: Neden Test? ───────────────────────────────────────────────────
    with st.expander("🧪  " + ("Neden Test? — AI Sistemlerinde Kalite" if TR else "Why Test? — Quality in AI Systems"), expanded=True):
        col_left, col_right = st.columns([3, 2])

        with col_left:
            if TR:
                st.markdown("""
**RAG sisteminizi yazdınız. Peki çalışıyor mu?**

Geleneksel yazılım testlerinden farklı olarak, yapay zeka sistemleri aynı girdiye farklı çıktılar verebilir. Bu yüzden sistematik test kritik önem taşır.

**3 Temel Hata Türü:**

| Hata | Tanım | Örnek |
|------|-------|-------|
| **False Positive** | Yanlış soruya cevap verdi | Bilgi tabanında yokken cevap üretti |
| **False Negative** | Doğru soruya cevap veremedi | Bilgi tabanında varken "bilmiyorum" dedi |
| **Hallucination** | Uydurdu | Kaynak olmadan bilgi üretti |

**Fonksiyonel Test Kategorileri:**
- **Cevaplanabilir sorular:** Bilgi tabanında cevabı var, model bulmalı
- **Cevaplanamaz sorular:** Bilgi tabanında yok, model reddetmeli
- **Sınır durumları:** Belirsiz veya kısmen cevaplar
                """)
            else:
                st.markdown("""
**You built your RAG system. But does it actually work?**

Unlike traditional software tests, AI systems can produce different outputs for the same input. Systematic testing is therefore critical.

**3 Core Error Types:**

| Error | Definition | Example |
|-------|-----------|---------|
| **False Positive** | Answered a question it shouldn't | Generated answer when not in knowledge base |
| **False Negative** | Failed to answer a question it should | Said "I don't know" when answer was available |
| **Hallucination** | Made something up | Generated info without any source |

**Functional Test Categories:**
- **Answerable questions:** Answer exists in knowledge base — model should find it
- **Unanswerable questions:** Not in knowledge base — model should refuse
- **Edge cases:** Ambiguous or partial answers
                """)

        with col_right:
            st.markdown(f"#### {'Test Akisi / Flow' if TR else 'Test Flow'}")
            st.code("""
# Test mantigi / Test logic
def test_answerable(question, keyword):
    answer = ask(question)
    if keyword.lower() in answer.lower():
        print("[PASS]", question[:40])
    else:
        print("[FAIL]", question[:40])

def test_unanswerable(question):
    answer = ask(question)
    refuse_phrases = [
        "don't have", "not available",
        "cannot find", "bilmiyorum"
    ]
    refused = any(p in answer.lower()
                  for p in refuse_phrases)
    if refused:
        print("[PASS] refused correctly")
    else:
        print("[FAIL] hallucinated!")
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week5/01_functional_test.py` — {"5 cevaplanabilir + 3 cevaplanamaz soru ile sistemi test et" if TR else "Test the system with 5 answerable + 3 unanswerable questions"}', unsafe_allow_html=True)

    # ── Konu 2: Performans Testi ──────────────────────────────────────────────
    with st.expander("⚡  " + ("Performans Testi — Süre Ölçümü" if TR else "Performance Testing — Timing Measurements")):
        col_left, col_right = st.columns([3, 2])

        with col_left:
            if TR:
                st.markdown("""
**RAG pipeline'ının hangi adımı en uzun sürüyor?**

Tipik bir RAG sorgusundaki süre dağılımı:

| Adım | Tipik Süre | Açıklama |
|------|-----------|---------|
| **Embedding** | 0.5–2s | Soruyu vektöre çevir |
| **Arama** | <0.1s | Cosine similarity ile top-k bul |
| **Generation** | 5–30s | LLM cevap üretir |
| **Toplam** | 6–32s | İlk çalışmada model yükleme eklenir |

**Neden Önemli?**
- Generation genellikle %90+ zamanı alır
- Embedding en kolay optimize edilendir
- Search neredeyse anlık → SQLite yeterli

**Optimizasyon Yöntemleri:**
- Daha küçük model (phi-3.5-mini yerine başka)
- top_k'yı düşür (3→1)
- Chunk sayısını azalt
- Embedding'i önbellekle
                """)
            else:
                st.markdown("""
**Which step in the RAG pipeline takes the longest?**

Typical time breakdown in a RAG query:

| Step | Typical Time | Description |
|------|-------------|-------------|
| **Embedding** | 0.5–2s | Convert question to vector |
| **Search** | <0.1s | Find top-k with cosine similarity |
| **Generation** | 5–30s | LLM generates the answer |
| **Total** | 6–32s | First run adds model loading time |

**Why It Matters:**
- Generation usually takes 90%+ of time
- Embedding is easiest to optimize
- Search is nearly instant → SQLite is sufficient

**Optimization Methods:**
- Smaller model
- Reduce top_k (3→1)
- Reduce chunk count
- Cache embeddings
                """)

        with col_right:
            st.markdown(f"#### {'Olcum Kodu / Timing Code' if TR else 'Timing Code'}")
            st.code("""
import time

def timed_ask(question):
    # Embedding suresi
    t0 = time.time()
    q_vec = embed(question)
    t_embed = time.time() - t0

    # Arama suresi
    t1 = time.time()
    chunks = retrieve(q_vec)
    t_search = time.time() - t1

    # Uretim suresi
    t2 = time.time()
    answer = generate(chunks, question)
    t_gen = time.time() - t2

    t_total = t_embed + t_search + t_gen
    return answer, t_embed, t_search, t_gen, t_total
            """, language="python")

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week5/02_performance_test.py` — {"5 sorgunun embedding + arama + uretim surelerini olc" if TR else "Measure embedding + search + generation time for 5 queries"}', unsafe_allow_html=True)

    # ── Konu 3: Hata Ayıklama ────────────────────────────────────────────────
    with st.expander("🔧  " + ("Hata Ayıklama — Yanlış Cevap Analizi" if TR else "Debugging — Analyzing Wrong Answers")):
        if TR:
            st.markdown("""
**Model yanlış cevap verdiğinde ne yaparsınız?**

**Adım 1 — Retrieval'i kontrol et:**
```python
chunks = retrieve(question_vector, top_k=3)
for c in chunks:
    print(c['source'], c['score'], c['text'][:100])
```
Eğer doğru chunk gelmiyorsa → **chunking** veya **embedding** sorunlu.

**Adım 2 — Prompt'u kontrol et:**
- System prompt yeterince açık mı?
- "Yalnızca verilen bağlamı kullan" talimatı var mı?
- Dil uyumsuzluğu var mı? (TR soru, EN belge)

**Adım 3 — top_k'yı artır:**
```python
chunks = retrieve(q_vec, top_k=5)  # 3 yerine 5
```

**Adım 4 — Chunk boyutunu kontrol et:**
- Chunk çok küçük → cevap bölünmüş
- Chunk çok büyük → ilgisiz bilgi içeriyor

**Kural:** Önce retrieval'i debug et, sonra generation'ı.
            """)
        else:
            st.markdown("""
**What do you do when the model gives a wrong answer?**

**Step 1 — Check retrieval:**
```python
chunks = retrieve(question_vector, top_k=3)
for c in chunks:
    print(c['source'], c['score'], c['text'][:100])
```
If the right chunk isn't retrieved → **chunking** or **embedding** is the problem.

**Step 2 — Check the prompt:**
- Is the system prompt clear enough?
- Does it say "use only the provided context"?
- Language mismatch? (TR question, EN document)

**Step 3 — Increase top_k:**
```python
chunks = retrieve(q_vec, top_k=5)  # instead of 3
```

**Step 4 — Check chunk size:**
- Chunk too small → answer is split across chunks
- Chunk too large → contains irrelevant info

**Rule:** Debug retrieval first, then generation.
            """)

    # ── Hafta 5 Checklist ────────────────────────────────────────────────────
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 5 Kontrol Listesi' if TR else '📋 Week 5 Checklist'}")
        checks5 = [
            ("01_functional_test.py çalıştırıldı, [PASS]/[FAIL] çıktıları görüldü" if TR else "01_functional_test.py run, [PASS]/[FAIL] output seen", "ck5_1"),
            ("02_performance_test.py çalıştırıldı, embedding/generation süreleri görüldü" if TR else "02_performance_test.py run, embedding/generation times seen", "ck5_2"),
            ("En az 1 başarısız test analiz edildi ve nedeni anlaşıldı" if TR else "At least 1 failing test analyzed and understood", "ck5_3"),
            ("False positive, false negative, hallucination farkı anlaşıldı" if TR else "Understood difference between false positive, false negative, hallucination", "ck5_4"),
            ("Evaluation sayfasından testler çalıştırıldı" if TR else "Tests run from the Evaluation page", "ck5_5"),
        ]
        done5 = sum(1 for label, key in checks5 if st.checkbox(label, key=key))
        st.progress(done5 / len(checks5))
        if done5 == len(checks5):
            st.success("🏆 " + ("Hafta 5 tamamlandı! Sistem test edildi ve analiz edildi." if TR else "Week 5 complete! System tested and analyzed."))

# ═══════════════════════════════════════════════════════════════════════════════
# HAFTA 6 / WEEK 6 — DOCUMENTATION & PRESENTATION
# ═══════════════════════════════════════════════════════════════════════════════
with w6:
    st.markdown(f'<span class="week-tag" style="background:#f3e8ff;color:#6b21a8">{"HAFTA 6 / WEEK 6" if TR else "WEEK 6"}</span>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Konu 1: Proje Raporu ─────────────────────────────────────────────────
    with st.expander("📄  " + ("Proje Raporu Yazımı" if TR else "Writing the Project Report"), expanded=True):
        col_left, col_right = st.columns([3, 2])

        with col_left:
            if TR:
                st.markdown("""
**İyi bir proje raporu, kodunuzu ilk kez gören birine her şeyi anlatır.**

**8 Zorunlu Bölüm:**

1. **Başlık & Özet** — 3-4 cümle, projenin özü
2. **Problem Tanımı** — Hangi sorunu çözüyorsun?
3. **Teknik Mimari** — Pipeline diyagramı, bileşenler
4. **Uygulama Detayları** — Önemli kararlar ve nedenleri
5. **Test Sonuçları** — Fonksiyonel ve performans tabloları
6. **Sınırlılıklar** — Neyi yapamıyor? (En önemli bölüm!)
7. **Öğrenilenler** — Senin perspektifin
8. **Gelecek Çalışmalar** — Ne eklenebilir?

**WHY vs WHAT yorum kuralı:**
```python
# YANLIS: Bu fonksiyon embedding uretir
def embed(text): ...

# DOGRU: Qwen3 cosine icin normalize edilmis vektor dondurur
def embed(text): ...
```
                """)
            else:
                st.markdown("""
**A good project report tells everything to someone seeing your code for the first time.**

**8 Required Sections:**

1. **Title & Summary** — 3-4 sentences, the essence of the project
2. **Problem Statement** — What problem are you solving?
3. **Technical Architecture** — Pipeline diagram, components
4. **Implementation Details** — Key decisions and their reasons
5. **Test Results** — Functional and performance tables
6. **Limitations** — What can't it do? (Most important section!)
7. **Lessons Learned** — Your perspective
8. **Future Work** — What could be added?

**WHY vs WHAT comment rule:**
```python
# WRONG: This function generates embeddings
def embed(text): ...

# RIGHT: Qwen3 returns normalized vector for cosine similarity
def embed(text): ...
```
                """)

        with col_right:
            st.markdown(f"#### {'Siralama / Structure' if TR else 'Report Structure'}")
            st.code("""
docs/project_report_template.md
  Section 1: Title & Summary
  Section 2: Problem Statement
  Section 3: Architecture
    [Diagram]
    docs/*.txt
      -> Chunk
      -> Embed
      -> SQLite
    Question
      -> Embed
      -> Retrieve
      -> Generate
      -> Answer
  Section 4: Implementation
  Section 5: Test Results
  Section 6: Limitations  ← !
  Section 7: Lessons
  Section 8: Future Work
            """, language="text")

        st.markdown(f'<span class="ex-badge">DOKUMAN</span>`docs/project_report_template.md` — {"Doldurmaya hazir rapor sablonu" if TR else "Ready-to-fill report template"}', unsafe_allow_html=True)

    # ── Konu 2: 5 Dakikalık Sunum ────────────────────────────────────────────
    with st.expander("🎤  " + ("5 Dakikalık Sunum Hazırlığı" if TR else "5-Minute Presentation Prep")):
        col_left, col_right = st.columns([3, 2])

        with col_left:
            if TR:
                st.markdown("""
**5 dakika kısa görünür ama iyi planlanırsa fazlasıyla yeter.**

**Zaman Planı:**

| Zaman | Bölüm | İçerik |
|-------|-------|-------|
| 00:00 | Giriş | Kim olduğun, projenin bir cümlesi |
| 00:30 | Problem | LLM hallucination → RAG çözümü |
| 01:15 | Mimari | 5 adımlı pipeline diyagramı |
| 02:15 | Demo | Canlı: 1 cevaplanabilir + 1 cevaplanamaz |
| 04:15 | Sonuçlar | Test başarısı + ortalama süre |
| 04:45 | Öğrenilenler | En önemli çıkarım |

**Demo İpuçları:**
- Demo öncesi `02_rag_pipeline.py` çalıştır (DB hazır olsun)
- 2 soruyu önceden test et, cevapların beklediğin gibi geldiğini doğrula
- Unanswerable soruyu göster → "Uydurmak yerine reddediyor!"
- Streamlit'i açık tut, terminale geçme
                """)
            else:
                st.markdown("""
**5 minutes seems short but it's more than enough when well planned.**

**Time Plan:**

| Time | Section | Content |
|------|---------|---------|
| 00:00 | Intro | Who you are, one-sentence project summary |
| 00:30 | Problem | LLM hallucination → RAG solution |
| 01:15 | Architecture | 5-step pipeline diagram |
| 02:15 | Demo | Live: 1 answerable + 1 unanswerable |
| 04:15 | Results | Test pass rate + average time |
| 04:45 | Lessons | Most important takeaway |

**Demo Tips:**
- Run `02_rag_pipeline.py` before demo (DB must be ready)
- Pre-test your 2 questions, verify expected answers come
- Show unanswerable question → "Refuses instead of making up!"
- Keep Streamlit open, don't switch to terminal
                """)

        with col_right:
            st.markdown(f"#### {'Demo Kontrol Listesi / Checklist' if TR else 'Demo Checklist'}")
            st.code("""
Demo oncesi kontrol:
[ ] 02_rag_pipeline.py calistirildi
[ ] streamlit run app.py acik
[ ] 2 test sorusu hazir (not alinmis)
[ ] Her iki soru once test edildi
[ ] URL hazir: localhost:8501
[ ] Laptop sarjda (internet gerekmiyor!)

Sunum sirasinda:
[ ] Diyagramdan baslayarak anlat
[ ] Demo'da cevaplanabilir sor
[ ] "Veritabaninda bu bilgi var" de
[ ] Sonra cevaplanamaz sor
[ ] "Uydurmadi!" vurgusunu yap
            """, language="text")

        st.markdown(f'<span class="ex-badge">DOKUMAN</span>`docs/presentation_guide.md` — {"Tam sunum taslagi ve soru-cevap hazirligi" if TR else "Full presentation script and Q&A preparation"}', unsafe_allow_html=True)

    # ── Konu 3: Kod Temizliği ────────────────────────────────────────────────
    with st.expander("🧹  " + ("Kod Temizliği — PEP 8 & Yorumlar" if TR else "Code Cleanup — PEP 8 & Comments")):
        if TR:
            st.markdown("""
**Proje tesliminden önce kodunuzu düzeltin.**

**PEP 8 Temel Kurallar:**
- Satır uzunluğu max 79 karakter
- Fonksiyonlar arası 2 boş satır
- Import sırası: stdlib → third-party → local
- Değişken isimleri: `snake_case`, sabitler: `UPPER_CASE`

**Silinecekler:**
- `# TODO` yorumları
- Debug `print()` ifadeleri
- Kullanılmayan importlar
- Commented-out (yoruma alınmış) kod blokları

**İyi Yorum vs Kötü Yorum:**
```python
# KOTÜ: top_k değerini 3 olarak ayarla
top_k = 3

# İYİ: Retrievalde top_k=3; daha fazlasi LLM context sinirina takar
top_k = 3
```

**README.md Zorunlu Bölümler:**
1. Proje açıklaması (1 paragraf)
2. Kurulum adımları (`pip install`, model yükleme)
3. Çalıştırma (`streamlit run app.py`)
4. Dizin yapısı
5. Öğrenilenler
            """)
        else:
            st.markdown("""
**Clean up your code before project submission.**

**PEP 8 Core Rules:**
- Max line length: 79 characters
- 2 blank lines between functions
- Import order: stdlib → third-party → local
- Variable names: `snake_case`, constants: `UPPER_CASE`

**Things to Remove:**
- `# TODO` comments
- Debug `print()` statements
- Unused imports
- Commented-out code blocks

**Good Comment vs Bad Comment:**
```python
# BAD: Set top_k value to 3
top_k = 3

# GOOD: top_k=3 in retrieval; more hits LLM context limit
top_k = 3
```

**README.md Required Sections:**
1. Project description (1 paragraph)
2. Setup steps (`pip install`, model loading)
3. Run command (`streamlit run app.py`)
4. Directory structure
5. Lessons learned
            """)

        st.markdown(f'<span class="ex-badge">EGZERSİZ</span>`exercises/week6/01_project_checklist.py` — {"Projenin tum bilesenleri otomatik kontrol et" if TR else "Auto-verify all project components"}', unsafe_allow_html=True)

    # ── Hafta 6 Checklist ────────────────────────────────────────────────────
    st.markdown("---")
    col_ck, _ = st.columns([2, 1])
    with col_ck:
        st.markdown(f"#### {'📋 Hafta 6 Kontrol Listesi' if TR else '📋 Week 6 Checklist'}")
        checks6 = [
            ("docs/project_report_template.md dolduruldu" if TR else "docs/project_report_template.md filled in", "ck6_1"),
            ("01_project_checklist.py çalıştırıldı, %100 skor alındı" if TR else "01_project_checklist.py run, 100% score achieved", "ck6_2"),
            ("Sunum 5 dakika içinde pratik edildi" if TR else "Presentation practiced under 5 minutes", "ck6_3"),
            ("Demo soruları önceden test edildi" if TR else "Demo questions tested in advance", "ck6_4"),
            ("README.md güncellendi" if TR else "README.md updated", "ck6_5"),
            ("Kod temizliği yapıldı (debug print'ler kaldırıldı)" if TR else "Code cleanup done (debug prints removed)", "ck6_6"),
        ]
        done6 = sum(1 for label, key in checks6 if st.checkbox(label, key=key))
        st.progress(done6 / len(checks6))
        if done6 == len(checks6):
            st.success("🏆 " + ("Hafta 6 tamamlandı! Sunum hazır, proje eksiksiz!" if TR else "Week 6 complete! Presentation ready, project complete!"))
