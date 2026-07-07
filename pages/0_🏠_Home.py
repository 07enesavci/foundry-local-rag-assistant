"""Ana sayfa / Home page — Müfredat genel bakışı"""
import streamlit as st

st.set_page_config(page_title="Home | RAG Learning Platform", page_icon="🏠", layout="wide")

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Gradient header */
.hero {
    background: linear-gradient(135deg, #0078d4 0%, #005a9e 50%, #003d6b 100%);
    border-radius: 16px;
    padding: 40px 48px;
    color: white;
    margin-bottom: 32px;
}
.hero h1 { font-size: 2.4rem; margin: 0 0 8px 0; font-weight: 700; }
.hero p  { font-size: 1.1rem; opacity: 0.9; margin: 0; }

/* Week cards */
.week-card {
    background: white;
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 24px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    height: 100%;
}
.week-card h3 { color: #0078d4; margin: 0 0 8px 0; font-size: 1.1rem; }
.week-card .badge {
    display: inline-block;
    background: #e8f4fd;
    color: #0078d4;
    border-radius: 20px;
    padding: 2px 12px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-bottom: 12px;
}
.week-card ul { margin: 0; padding-left: 18px; color: #444; line-height: 1.8; }

/* Stat metric box */
.stat-box {
    background: #f8f9fa;
    border-left: 4px solid #0078d4;
    border-radius: 0 8px 8px 0;
    padding: 16px 20px;
    margin-bottom: 12px;
}
.stat-box .num { font-size: 2rem; font-weight: 700; color: #0078d4; }
.stat-box .label { font-size: 0.85rem; color: #666; margin-top: 2px; }

/* Phase badge */
.phase-badge {
    background: #fff3cd;
    border: 1px solid #ffc107;
    border-radius: 8px;
    padding: 12px 20px;
    margin-bottom: 24px;
}

/* Tech stack pills */
.tech-pill {
    display: inline-block;
    background: #f0f4ff;
    border: 1px solid #c5d0f0;
    color: #3050c0;
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.85rem;
    font-weight: 500;
    margin: 4px;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ─────────────────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

c1, c2 = st.columns([9, 1])
with c2:
    if st.button("🇬🇧 EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

if TR:
    st.markdown("""
    <div class="hero">
        <h1>🤖 Local RAG AI Assistant</h1>
        <p>Microsoft Foundry Local · 100% Çevrimdışı · Summer School 2026</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="hero">
        <h1>🤖 Local RAG AI Assistant</h1>
        <p>Microsoft Foundry Local · 100% Offline · Summer School 2026</p>
    </div>
    """, unsafe_allow_html=True)

# ── Stats ─────────────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""<div class="stat-box"><div class="num">16</div>
    <div class="label">Exercise Scripts</div></div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""<div class="stat-box"><div class="num">5</div>
    <div class="label">Streamlit Pages</div></div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""<div class="stat-box"><div class="num">38</div>
    <div class="label">Quiz Questions</div></div>""", unsafe_allow_html=True)
with col4:
    st.markdown("""<div class="stat-box"><div class="num">35+</div>
    <div class="label">Glossary Terms</div></div>""", unsafe_allow_html=True)

st.markdown("---")

# ── Curriculum ────────────────────────────────────────────────────────────────
st.subheader("📅 " + ("Müfredat / Curriculum" if TR else "Curriculum"))

col_w1, col_w2 = st.columns(2)

with col_w1:
    if TR:
        st.markdown("""
        <div class="week-card">
            <span class="badge">HAFTA 1</span>
            <h3>RAG Temelleri & Foundry Local</h3>
            <ul>
                <li>RAG nedir? (Retrieve → Augment → Generate)</li>
                <li>Microsoft Foundry Local kurulumu</li>
                <li>Python proje yapısı & modül sistemi</li>
                <li>İlk LLM çağrısı (phi-3.5-mini)</li>
                <li>Offline AI neden önemli?</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card">
            <span class="badge">WEEK 1</span>
            <h3>RAG Foundations & Foundry Local</h3>
            <ul>
                <li>What is RAG? (Retrieve → Augment → Generate)</li>
                <li>Microsoft Foundry Local setup</li>
                <li>Python project structure & module system</li>
                <li>First LLM call (phi-3.5-mini)</li>
                <li>Why offline AI matters</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

with col_w2:
    if TR:
        st.markdown("""
        <div class="week-card">
            <span class="badge">HAFTA 2</span>
            <h3>Embedding, SQLite & Prompt Engineering</h3>
            <ul>
                <li>Embedding nedir? (qwen3-embedding-0.6b)</li>
                <li>Cosine Similarity — formül & uygulama</li>
                <li>SQLite ile vektör deposu</li>
                <li>Prompt Engineering — 3 strateji karşılaştırması</li>
                <li>RAG pipeline bütünleştirme</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card">
            <span class="badge">WEEK 2</span>
            <h3>Embedding, SQLite & Prompt Engineering</h3>
            <ul>
                <li>What is an Embedding? (qwen3-embedding-0.6b)</li>
                <li>Cosine Similarity — formula & implementation</li>
                <li>Vector store with SQLite</li>
                <li>Prompt Engineering — 3 strategy comparison</li>
                <li>RAG pipeline integration</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── Phase 2 Curriculum ────────────────────────────────────────────────────────
st.subheader("🔧 " + ("Faz 2 — Proje Uygulaması / Phase 2 Curriculum" if TR else "Phase 2 — Project Implementation"))

col_w3, col_w4 = st.columns(2)

with col_w3:
    if TR:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #e65100;">
            <span class="badge" style="background:#fff3e0;color:#e65100;">HAFTA 3</span>
            <h3 style="color:#e65100;">Ingest & Retrieval Pipeline</h3>
            <ul>
                <li>Belge parçalama stratejileri (chunking)</li>
                <li>Embedding üret, SQLite'a kaydet</li>
                <li>Cosine similarity ile retrieval fonksiyonu</li>
                <li>Tam ingest pipeline sıfırdan</li>
                <li>src/ingest.py ve src/retrieval.py inceleme</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #e65100;">
            <span class="badge" style="background:#fff3e0;color:#e65100;">WEEK 3</span>
            <h3 style="color:#e65100;">Ingest & Retrieval Pipeline</h3>
            <ul>
                <li>Document chunking strategies</li>
                <li>Generate embeddings, store in SQLite</li>
                <li>Retrieval function with cosine similarity</li>
                <li>Full ingest pipeline from scratch</li>
                <li>Study src/ingest.py and src/retrieval.py</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

with col_w4:
    if TR:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #c62828;">
            <span class="badge" style="background:#fce4ec;color:#c62828;">HAFTA 4</span>
            <h3 style="color:#c62828;">LLM Integration & Chatbot</h3>
            <ul>
                <li>phi-3.5-mini ile chat client kurulumu</li>
                <li>System prompt stratejileri karşılaştırması</li>
                <li>Tam RAG pipeline (Chunk→Embed→Store→Retrieve→Generate)</li>
                <li>Kaynak gösterimli CLI chatbot</li>
                <li>Streamlit arayüzüyle karşılaştırma</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #c62828;">
            <span class="badge" style="background:#fce4ec;color:#c62828;">WEEK 4</span>
            <h3 style="color:#c62828;">LLM Integration & Chatbot</h3>
            <ul>
                <li>Set up chat client with phi-3.5-mini</li>
                <li>Compare system prompt strategies</li>
                <li>Full RAG pipeline (Chunk→Embed→Store→Retrieve→Generate)</li>
                <li>CLI chatbot with source citation</li>
                <li>Compare with Streamlit interface</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── Phase 3 Curriculum ────────────────────────────────────────────────────────
st.subheader("🧪 " + ("Faz 3 — Test & Dokümantasyon / Phase 3 Curriculum" if TR else "Phase 3 — Testing & Documentation"))

col_w5, col_w6 = st.columns(2)

with col_w5:
    if TR:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #00796b;">
            <span class="badge" style="background:#e0f2f1;color:#00796b;">HAFTA 5</span>
            <h3 style="color:#00796b;">System Testing & Evaluation</h3>
            <ul>
                <li>Fonksiyonel test: cevaplanabilir vs cevaplanamaz</li>
                <li>Performans ölçümü: embedding vs generation süresi</li>
                <li>Hata ayıklama: retrieved chunk analizi</li>
                <li>Test başarı kriterleri ve raporlama</li>
                <li>Optimizasyon yöntemleri</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #00796b;">
            <span class="badge" style="background:#e0f2f1;color:#00796b;">WEEK 5</span>
            <h3 style="color:#00796b;">System Testing & Evaluation</h3>
            <ul>
                <li>Functional test: answerable vs unanswerable</li>
                <li>Performance measurement: embedding vs generation time</li>
                <li>Debugging: retrieved chunk analysis</li>
                <li>Test success criteria and reporting</li>
                <li>Optimization methods</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

with col_w6:
    if TR:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #6b21a8;">
            <span class="badge" style="background:#f3e8ff;color:#6b21a8;">HAFTA 6</span>
            <h3 style="color:#6b21a8;">Documentation & Final Presentation</h3>
            <ul>
                <li>Proje raporu yazımı (şablonla)</li>
                <li>README.md güncelleme</li>
                <li>Kod temizliği ve yorumlar</li>
                <li>5 dakikalık sunum hazırlığı</li>
                <li>Demo günü: canlı demo + soru-cevap</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="week-card" style="border-top:3px solid #6b21a8;">
            <span class="badge" style="background:#f3e8ff;color:#6b21a8;">WEEK 6</span>
            <h3 style="color:#6b21a8;">Documentation & Final Presentation</h3>
            <ul>
                <li>Write project report (with template)</li>
                <li>Update README.md</li>
                <li>Code cleanup and comments</li>
                <li>Prepare 5-minute presentation</li>
                <li>Demo day: live demo + Q&A</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── Tech Stack ────────────────────────────────────────────────────────────────
st.subheader("⚙️ Tech Stack")
st.markdown("""
<div style="margin: 8px 0 24px 0;">
  <span class="tech-pill">🐍 Python 3.11+</span>
  <span class="tech-pill">🤖 Microsoft Foundry Local</span>
  <span class="tech-pill">💬 Phi-3.5 Mini (3.8B)</span>
  <span class="tech-pill">🧮 Qwen3-Embedding-0.6b</span>
  <span class="tech-pill">🗄️ SQLite</span>
  <span class="tech-pill">🌐 Streamlit 1.58</span>
  <span class="tech-pill">📐 NumPy</span>
  <span class="tech-pill">🔒 100% Offline</span>
</div>
""", unsafe_allow_html=True)

# ── Navigation ────────────────────────────────────────────────────────────────
st.subheader("🗺️ " + ("Başlangıç Rehberi / Getting Started" if TR else "Getting Started"))

col_a, col_b, col_c, col_d, col_e = st.columns(5)

cards = [
    ("🤖", "RAG Chatbot", "Mevcut bilgi tabanıyla sohbet et" if TR else "Chat with the knowledge base", "#0078d4"),
    ("📖", "Learn", "Kavramları öğren, demo izle" if TR else "Learn concepts with live demos", "#107c10"),
    ("🔬", "Exercises", "16 egzersizi çalıştır" if TR else "Run 16 exercise scripts", "#8764b8"),
    ("📊", "Quiz", "Bilgini test et (38 soru)" if TR else "Test your knowledge (38 questions)", "#d83b01"),
    ("📋", "Evaluation", "Proje durumu ve test paneli" if TR else "Project status and test panel", "#6b21a8"),
]

for col, (icon, title, desc, color) in zip([col_a, col_b, col_c, col_d, col_e], cards):
    with col:
        st.markdown(f"""
        <div style="border:1px solid #e0e0e0; border-radius:12px; padding:20px; text-align:center;
                    box-shadow:0 2px 8px rgba(0,0,0,0.07); height:140px;">
          <div style="font-size:2rem">{icon}</div>
          <div style="font-weight:700; color:{color}; margin:8px 0 4px">{title}</div>
          <div style="font-size:0.82rem; color:#666">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.caption("🏫 Microsoft Summer School 2026 · Built with Microsoft Foundry Local · Enes Avcı")
