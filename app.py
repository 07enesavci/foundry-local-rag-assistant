import streamlit as st
from src.database import chunk_count
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer

st.set_page_config(
    page_title="RAG Chatbot | Foundry Local",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Cached resources ──────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_embedding_client():
    from src.foundry_client import get_embedding_client
    return get_embedding_client()

@st.cache_resource(show_spinner=False)
def load_chat_client():
    from src.foundry_client import get_chat_client
    return get_chat_client()

@st.cache_resource(show_spinner=False)
def init_knowledge_base():
    from src.ingest import ingest_documents
    emb = load_embedding_client()
    ingest_documents(emb_client=emb)
    return True

# ── Sidebar CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
.sb-header {
    background: linear-gradient(135deg, #0078d4 0%, #003d6b 100%);
    border-radius: 10px; padding: 16px 18px; color: white; margin-bottom: 16px;
}
.sb-header h3 { margin: 0 0 2px 0; font-size: 1.1rem; font-weight: 700; }
.sb-header p  { margin: 0; font-size: 0.78rem; opacity: 0.85; }
.sb-model-row {
    display: flex; align-items: center; gap: 8px;
    background: #f0f4f8; border-radius: 8px;
    padding: 8px 12px; margin: 5px 0; font-size: 0.83rem;
}
.sb-model-dot { width: 8px; height: 8px; border-radius: 50%;
    background: #107c10; flex-shrink: 0; }
.sb-step { display: flex; gap: 8px; margin: 5px 0; font-size: 0.82rem; color: #333; }
.sb-step-num {
    background: #0078d4; color: white; border-radius: 50%;
    width: 20px; height: 20px; min-width: 20px;
    text-align: center; line-height: 20px;
    font-size: 0.7rem; font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ── Language toggle ──────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

TR = st.session_state["lang"] == "TR"

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    col_lang1, col_lang2 = st.columns([7, 3])
    with col_lang2:
        if st.button("🇬🇧 EN" if TR else "🇹🇷 TR", use_container_width=True):
            st.session_state["lang"] = "EN" if TR else "TR"
            st.rerun()

    if TR:
        st.markdown("""<div class="sb-header">
            <h3>🤖 RAG Sohbet Botu</h3>
            <p>Microsoft Foundry Local · %100 Çevrimdışı</p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class="sb-header">
            <h3>🤖 RAG Chatbot</h3>
            <p>Microsoft Foundry Local · 100% Offline</p>
        </div>""", unsafe_allow_html=True)

    st.markdown(("**📚 Bilgi Tabanı**" if TR else "**📚 Knowledge Base**"))
    kb_ready = False
    try:
        with st.spinner("Embedding modeli yükleniyor..." if TR else "Loading embedding model..."):
            emb_client = load_embedding_client()
        with st.spinner("Bilgi tabanı hazırlanıyor..." if TR else "Initializing knowledge base..."):
            init_knowledge_base()
        kb_ready = True
        count = chunk_count()
        st.success(f"Hazır — {count} parça yüklendi" if TR else f"Ready — {count} chunks loaded")
    except Exception as e:
        st.error(f"Bilgi tabanı hatası: {e}" if TR else f"Knowledge base error: {e}")

    if st.button(
        "🔄 Belgeleri Yeniden İşle" if TR else "🔄 Re-ingest Documents",
        disabled=not kb_ready, use_container_width=True,
    ):
        with st.spinner("Tüm belgeler yeniden işleniyor..." if TR else "Re-ingesting all documents..."):
            from src.ingest import ingest_documents
            init_knowledge_base.clear()
            ingest_documents(emb_client=emb_client, force=True)
            init_knowledge_base()
        st.success("Tamamlandı!" if TR else "Done!")
        st.rerun()

    st.divider()
    st.markdown("**🧠 Modeller**" if TR else "**🧠 Models**")
    embed_label = "Gömme Modeli" if TR else "Embedding"
    chat_label = "Sohbet Modeli" if TR else "Chat"
    st.markdown(f"""
<div class="sb-model-row">
    <div class="sb-model-dot"></div>
    <div><b>{embed_label}</b><br><span style="color:#666;font-size:0.77rem">qwen3-embedding-0.6b</span></div>
</div>
<div class="sb-model-row">
    <div class="sb-model-dot"></div>
    <div><b>{chat_label}</b><br><span style="color:#666;font-size:0.77rem">phi-3.5-mini (3.8B)</span></div>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.markdown("**ℹ️ Nasıl çalışır**" if TR else "**ℹ️ How it works**")
    if TR:
        st.markdown("""
<div class="sb-step">
  <div class="sb-step-num">1</div>
  <div><b>Getir</b> — soruyu vektöre çevir → cosine arama</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">2</div>
  <div><b>Zenginleştir</b> — en iyi 3 parça prompt'a eklenir</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">3</div>
  <div><b>Üret</b> — LLM sadece bağlamı kullanarak cevap verir</div>
</div>
""", unsafe_allow_html=True)
    else:
        st.markdown("""
<div class="sb-step">
  <div class="sb-step-num">1</div>
  <div><b>Retrieve</b> — embed question → cosine search</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">2</div>
  <div><b>Augment</b> — top-3 chunks added to prompt</div>
</div>
<div class="sb-step">
  <div class="sb-step-num">3</div>
  <div><b>Generate</b> — LLM answers using context only</div>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.caption("🏫 Microsoft Summer School 2026")

# ── Main chat area ────────────────────────────────────────────────────────────
if TR:
    st.title("🤖 Yerel RAG Yapay Zeka Asistanı")
    st.caption("**Microsoft Foundry Local** ile çalışır · %100 çevrimdışı · Bulut gerekmez")
else:
    st.title("🤖 Local RAG AI Assistant")
    st.caption("Powered by **Microsoft Foundry Local** · 100% offline · No cloud needed")
st.markdown("---")

chat_ready = False
try:
    with st.spinner("Sohbet modeli yükleniyor (ilk seferde birkaç dakika sürebilir)..." if TR else "Loading chat model (first time may take a few minutes)..."):
        chat_client = load_chat_client()
    chat_ready = True
except Exception as e:
    st.error(f"Sohbet modeli hatası: {e}" if TR else f"Chat model error: {e}")
    st.stop()

if not kb_ready:
    st.warning("Bilgi tabanı hazır değil. Kenar çubuğundaki hataları kontrol edin." if TR else "Knowledge base is not ready. Check the sidebar for errors.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

sources_label = "📄 Kullanılan kaynaklar" if TR else "📄 Sources used"
relevance_label = "alaka düzeyi" if TR else "relevance"

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander(sources_label):
                for s in msg["sources"]:
                    score_pct = int(s["score"] * 100)
                    st.markdown(f"**{s['source']}** — {relevance_label}: `{score_pct}%`")
                    st.markdown(f"> {s['content'][:300]}...")

chat_placeholder = "Belgeleriniz hakkında bir soru sorun..." if TR else "Ask a question about your documents..."

if question := st.chat_input(chat_placeholder):
    if not question.strip():
        st.stop()

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Bilgi tabanında aranıyor ve cevap üretiliyor..." if TR else "Searching knowledge base and generating answer..."):
            chunks = find_relevant_chunks(emb_client, question, top_k=3)
            answer = generate_answer(chat_client, question, chunks, lang="TR" if TR else "EN")

        st.markdown(answer)

        if chunks:
            with st.expander(sources_label):
                for c in chunks:
                    score_pct = int(c["score"] * 100)
                    st.markdown(f"**{c['source']}** — {relevance_label}: `{score_pct}%`")
                    st.markdown(f"> {c['content'][:300]}...")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": chunks
    })
