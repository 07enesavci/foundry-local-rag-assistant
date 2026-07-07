"""Exercise scriptlerini tarayicidan calistir / Run exercise scripts from the browser"""
import streamlit as st
import subprocess
import sys
import os

st.set_page_config(page_title="Exercises | RAG Platform", page_icon="🔬", layout="wide")

st.markdown("""
<style>
.page-header {
    background: linear-gradient(135deg, #8764b8 0%, #5c3d8f 100%);
    border-radius: 14px; padding: 28px 36px; color: white; margin-bottom: 28px;
}
.page-header h2 { margin: 0 0 6px 0; font-size: 1.8rem; font-weight: 700; }
.page-header p  { margin: 0; opacity: 0.85; font-size: 1rem; }

.ex-card {
    background: white;
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    transition: box-shadow 0.2s;
}
.ex-card:hover { box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.ex-card-header { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.ex-num {
    background: #8764b8; color: white; border-radius: 8px;
    padding: 4px 10px; font-weight: 700; font-size: 0.85rem;
}
.ex-title { font-weight: 700; font-size: 1.05rem; color: #1a1a1a; }
.ex-desc { color: #555; font-size: 0.9rem; margin-bottom: 12px; }
.tag-foundry {
    display: inline-block; background: #fff3e0; color: #e65100;
    border: 1px solid #ffcc80; border-radius: 20px;
    padding: 2px 10px; font-size: 0.78rem; font-weight: 600; margin-bottom: 10px;
}
.tag-fast {
    display: inline-block; background: #e8f5e9; color: #2e7d32;
    border: 1px solid #a5d6a7; border-radius: 20px;
    padding: 2px 10px; font-size: 0.78rem; font-weight: 600; margin-bottom: 10px;
}
.week-divider {
    border-left: 4px solid #8764b8;
    padding-left: 14px;
    margin: 24px 0 16px 0;
    font-size: 1.1rem; font-weight: 700; color: #5c3d8f;
}
</style>
""", unsafe_allow_html=True)

if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

c1, c2 = st.columns([9, 1])
with c2:
    if st.button("🇬🇧 EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

if TR:
    st.markdown("""<div class="page-header">
        <h2>🔬 Egzersizler</h2>
        <p>Her script bağımsız çalışır · Çıktıyı burada gör · Kodu incele</p>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="page-header">
        <h2>🔬 Exercises</h2>
        <p>Each script runs standalone · See output here · Inspect the code</p>
    </div>""", unsafe_allow_html=True)

PYTHON = sys.executable
BASE = os.path.dirname(os.path.dirname(__file__))

WEEKS = [
    {
        "label": "📅 Hafta 1 — RAG & Foundry Local" if TR else "📅 Week 1 — RAG & Foundry Local",
        "color": "#0078d4",
        "items": [
            {
                "num": "W1-01",
                "title": "Hello Foundry Local",
                "file": "exercises/week1/01_hello_foundry.py",
                "desc": "Foundry Local SDK ile ilk bağlantı — phi-3.5-mini'ye ilk mesajı gönder." if TR else
                        "First connection with Foundry Local SDK — send the first message to phi-3.5-mini.",
                "foundry": True,
                "timeout": 120,
                "stdin": "",
            },
            {
                "num": "W1-02",
                "title": "RAG Roleplay",
                "file": "exercises/week1/02_rag_roleplay.py",
                "desc": "LLM olmadan RAG'ın 3 adımını elle simüle et. Anahtar kelime eşleştirmesiyle gerçek dokümanları ara." if TR else
                        "Simulate RAG's 3 steps manually without LLM. Search real docs with keyword matching.",
                "foundry": False,
                "timeout": 10,
                "stdin": "RAG reduces hallucination by grounding answers in real documents.\n",
            },
            {
                "num": "W1-03",
                "title": "Project Structure",
                "file": "exercises/week1/03_project_structure.py",
                "desc": "Proje dizin ağacını, modül sistemini ve import nasıl çalışır adım adım gör." if TR else
                        "See the project directory tree, module system, and how imports work step by step.",
                "foundry": False,
                "timeout": 12,
                "stdin": "",
            },
        ]
    },
    {
        "label": "📅 Hafta 2 — Embedding & SQLite" if TR else "📅 Week 2 — Embedding & SQLite",
        "color": "#8764b8",
        "items": [
            {
                "num": "W2-01",
                "title": "Embedding Demo",
                "file": "exercises/week2/01_embedding_demo.py",
                "desc": "5 cümleyi embed et, benzerlik matrisini gör, en yakın çifti bul." if TR else
                        "Embed 5 sentences, see the similarity matrix, find the closest pair.",
                "foundry": True,
                "timeout": 180,
                "stdin": "",
            },
            {
                "num": "W2-02",
                "title": "Cosine Similarity",
                "file": "exercises/week2/02_cosine_similarity.py",
                "desc": "Formülü 4 farklı örnekte adım adım uygula, NumPy ile karşılaştır." if TR else
                        "Apply the formula step by step in 4 examples, verify with NumPy.",
                "foundry": False,
                "timeout": 12,
                "stdin": "",
            },
            {
                "num": "W2-03",
                "title": "SQLite Sandbox",
                "file": "exercises/week2/03_sqlite_sandbox.py",
                "desc": "Tablo oluştur, veri ekle, 4 farklı SQL sorgusu çalıştır." if TR else
                        "Create a table, insert data, run 4 different SQL queries.",
                "foundry": False,
                "timeout": 12,
                "stdin": "",
            },
            {
                "num": "W2-04",
                "title": "Prompt Engineering",
                "file": "exercises/week2/04_prompt_engineering.py",
                "desc": "Aynı soruya 3 farklı prompt stratejisi uygula, kelime sayısı ve tonu karşılaştır." if TR else
                        "Apply 3 different prompt strategies to the same question, compare word count and tone.",
                "foundry": True,
                "timeout": 240,
                "stdin": "",
            },
        ]
    },
    {
        "label": "📅 Hafta 3 — Ingest & Retrieval" if TR else "📅 Week 3 — Ingest & Retrieval",
        "color": "#e65100",
        "items": [
            {
                "num": "W3-01",
                "title": "Document Chunker",
                "file": "exercises/week3/01_document_chunker.py",
                "desc": "3 farklı parçalama stratejisini karşılaştır: paragraf, boyut, cümle." if TR else
                        "Compare 3 chunking strategies: paragraph, size-limited, sentence-based.",
                "foundry": False,
                "timeout": 12,
                "stdin": "",
            },
            {
                "num": "W3-02",
                "title": "Embed and Store",
                "file": "exercises/week3/02_embed_and_store.py",
                "desc": "5 chunk'ı embed et, SQLite'a JSON vektör olarak kaydet, doğrula." if TR else
                        "Embed 5 chunks, store as JSON vectors in SQLite, verify.",
                "foundry": True,
                "timeout": 120,
                "stdin": "",
            },
            {
                "num": "W3-03",
                "title": "Retrieval Function",
                "file": "exercises/week3/03_retrieval_function.py",
                "desc": "DB'den chunk yükle, cosine similarity ile top-3 retrieval fonksiyonu yaz." if TR else
                        "Load chunks from DB, write top-3 retrieval function with cosine similarity.",
                "foundry": True,
                "timeout": 120,
                "stdin": "",
            },
        ]
    },
    {
        "label": "📅 Hafta 4 — LLM & RAG Pipeline" if TR else "📅 Week 4 — LLM & RAG Pipeline",
        "color": "#c62828",
        "items": [
            {
                "num": "W4-01",
                "title": "LLM Warmup",
                "file": "exercises/week4/01_llm_warmup.py",
                "desc": "phi-3.5-mini yükle, 3 farklı system prompt stratejisini karşılaştır." if TR else
                        "Load phi-3.5-mini, compare 3 different system prompt strategies.",
                "foundry": True,
                "timeout": 300,
                "stdin": "",
            },
            {
                "num": "W4-02",
                "title": "Full RAG Pipeline",
                "file": "exercises/week4/02_rag_pipeline.py",
                "desc": "Chunk → Embed → Store → Retrieve → Generate — tam pipeline sıfırdan." if TR else
                        "Chunk → Embed → Store → Retrieve → Generate — full pipeline from scratch.",
                "foundry": True,
                "timeout": 360,
                "stdin": "",
            },
            {
                "num": "W4-03",
                "title": "CLI Chatbot",
                "file": "exercises/week4/03_cli_chatbot.py",
                "desc": "Kaynak gösterimli terminal chatbot — soru-cevap döngüsü." if TR else
                        "Terminal chatbot with source citation — question-answer loop.",
                "foundry": True,
                "timeout": 30,
                "stdin": "cik\n",
            },
        ]
    },
    {
        "label": "📅 Hafta 5 — Testing & Evaluation" if TR else "📅 Week 5 — Testing & Evaluation",
        "color": "#00796b",
        "items": [
            {
                "num": "W5-01",
                "title": "Functional Test",
                "file": "exercises/week5/01_functional_test.py",
                "desc": "5 cevaplanabilir + 3 cevaplanamaz soru ile RAG sistemini test et." if TR else
                        "Test the RAG system with 5 answerable + 3 unanswerable questions.",
                "foundry": True,
                "timeout": 600,
                "stdin": "",
            },
            {
                "num": "W5-02",
                "title": "Performance Test",
                "file": "exercises/week5/02_performance_test.py",
                "desc": "5 sorgunun yanıt süresini ölç: embedding, arama ve üretim adımlarını karşılaştır." if TR else
                        "Measure response time for 5 queries: compare embedding, search, and generation steps.",
                "foundry": True,
                "timeout": 900,
                "stdin": "",
            },
        ]
    },
    {
        "label": "📅 Hafta 6 — Documentation & Presentation" if TR else "📅 Week 6 — Documentation & Presentation",
        "color": "#6b21a8",
        "items": [
            {
                "num": "W6-01",
                "title": "Project Checklist",
                "file": "exercises/week6/01_project_checklist.py",
                "desc": "Projenin tüm bileşenlerini otomatik kontrol et — Foundry gerekmez, ~2s." if TR else
                        "Auto-verify all project components are complete — no Foundry needed, ~2s.",
                "foundry": False,
                "timeout": 30,
                "stdin": "",
            },
        ]
    },
]


def run_script(file: str, timeout: int, stdin: str = "") -> tuple:
    full = os.path.join(BASE, file)
    if not os.path.exists(full):
        return f"Dosya bulunamadı / File not found: {file}", False
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run(
            [PYTHON, full],
            capture_output=True, text=True,
            timeout=timeout, cwd=BASE,
            input=stdin or "",
            encoding="utf-8", env=env,
        )
        out = result.stdout or ""
        if result.stderr:
            out += f"\n--- STDERR ---\n{result.stderr}"
        return out, result.returncode == 0
    except subprocess.TimeoutExpired:
        return f"⏱ Timeout ({timeout}s) — Bu script uzun sürer, terminalde çalıştır:\npython {file}", False
    except Exception as e:
        return f"Hata / Error: {e}", False


for week in WEEKS:
    st.markdown(f'<div class="week-divider">{week["label"]}</div>', unsafe_allow_html=True)

    for ex in week["items"]:
        tag_html = (
            '<span class="tag-foundry">⚡ Foundry Local gerekli / required</span>'
            if ex["foundry"] else
            '<span class="tag-fast">⚡ Hızlı / Fast (~1s)</span>'
        )

        with st.expander(f"**{ex['num']}** — {ex['title']}"):
            st.markdown(f'<div class="ex-desc">{ex["desc"]}</div>{tag_html}', unsafe_allow_html=True)

            col_run, col_code, col_hint = st.columns([1, 1, 3])
            with col_run:
                run_btn = st.button(
                    "▶ Çalıştır" if TR else "▶ Run",
                    key=f"run_{ex['num']}",
                    type="primary",
                )
            with col_code:
                show_code = st.toggle(
                    "Kodu gör" if TR else "Show code",
                    key=f"code_{ex['num']}",
                )
            with col_hint:
                st.caption(f"Terminal: `python {ex['file']}`")

            if show_code:
                full_path = os.path.join(BASE, ex["file"])
                if os.path.exists(full_path):
                    with open(full_path, "r", encoding="utf-8") as f:
                        st.code(f.read(), language="python")
                else:
                    st.warning(f"Dosya bulunamadı: {ex['file']}")

            if run_btn:
                with st.spinner(f"{'Çalışıyor' if TR else 'Running'}: {ex['title']}..."):
                    output, success = run_script(ex["file"], ex["timeout"], ex["stdin"])

                if success:
                    st.success("✅ " + ("Başarıyla tamamlandı!" if TR else "Completed successfully!"))
                else:
                    st.error("❌ " + ("Hata oluştu." if TR else "Error occurred."))

                st.code(output or "(Çıktı yok / No output)", language="text")

st.markdown("---")
if TR:
    st.info("💡 **İpucu:** Foundry gerektiren scriptler (W1-01, W2-01, W2-04, W3-02, W3-03, W4-01, W4-02, W4-03, W5-01, W5-02) modeli yükler. İlk kez açıyorsan RAG Chatbot sayfasından modeli önceden yükle — tekrar yüklemez.")
else:
    st.info("💡 **Tip:** Foundry scripts (W1-01, W2-01, W2-04, W3-02, W3-03, W4-01, W4-02, W4-03, W5-01, W5-02) load the model. If it's your first time, load models from the RAG Chatbot page first — they won't reload.")
