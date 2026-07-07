"""Interaktif quiz ve degerlendirme / Interactive quiz and evaluation"""
import streamlit as st

st.set_page_config(page_title="Quiz | RAG Platform", page_icon="📊", layout="centered")

st.markdown("""
<style>
.page-header {
    background: linear-gradient(135deg, #d83b01 0%, #a02800 100%);
    border-radius: 14px; padding: 28px 36px; color: white; margin-bottom: 28px;
}
.page-header h2 { margin: 0 0 6px 0; font-size: 1.8rem; font-weight: 700; }
.page-header p  { margin: 0; opacity: 0.85; font-size: 1rem; }

.q-card {
    background: white;
    border: 1px solid #e8e8e8;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.q-num {
    display: inline-block;
    background: #d83b01; color: white;
    border-radius: 50%; width: 28px; height: 28px;
    text-align: center; line-height: 28px;
    font-weight: 700; font-size: 0.85rem; margin-right: 10px;
}
.q-text { font-weight: 600; font-size: 1rem; color: #1a1a1a; }

.score-great { color: #107c10; font-size: 1.1rem; font-weight: 700; }
.score-ok    { color: #0078d4; font-size: 1.1rem; font-weight: 700; }
.score-low   { color: #d83b01; font-size: 1.1rem; font-weight: 700; }

.open-q {
    background: #f8f9fa;
    border-left: 4px solid #d83b01;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin-bottom: 10px;
    font-weight: 600;
}
.answer-key {
    background: #e8f5e9;
    border: 1px solid #a5d6a7;
    border-radius: 8px;
    padding: 12px 16px;
    font-size: 0.92rem;
    color: #1b5e20;
}
</style>
""", unsafe_allow_html=True)

# ── Lang ──────────────────────────────────────────────────────────────────────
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
        <h2>📊 Quiz</h2>
        <p>Hafta 1-6 · 5 çoktan seçmeli · 2 açık uçlu · Anında değerlendirme</p>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="page-header">
        <h2>📊 Quiz</h2>
        <p>Week 1-6 · 5 multiple choice · 2 open-ended · Instant feedback</p>
    </div>""", unsafe_allow_html=True)

# ── Quiz data ─────────────────────────────────────────────────────────────────
QUIZZES = {
    "week1": {
        "title": "Hafta 1 — RAG & Foundry Local",
        "questions": [
            {
                "q": "RAG kısaltması neyi ifade eder? / What does RAG stand for?",
                "options": ["Random Access Generation", "Retrieval-Augmented Generation",
                            "Rapid AI Generation", "Recursive Augmented Grammar"],
                "answer": 1,
                "explanation": "RAG = **Retrieve** (Getir) + **Augment** (Zenginleştir) + **Generate** (Üret). Bu 3 adım LLM'in gerçek belgelere dayanarak cevap üretmesini sağlar.",
            },
            {
                "q": "Foundry Local'in en önemli özelliği hangisidir? / Most important feature?",
                "options": ["Bulut tabanlı çalışır / Works on cloud",
                            "Sadece GPU ile çalışır / Only works with GPU",
                            "Çıkarım için internet gerekmez / No internet for inference",
                            "Yalnızca Windows'ta çalışır / Only on Windows"],
                "answer": 2,
                "explanation": "Foundry Local modelleri yerel çalıştırır. **Çıkarım (inference) için** internet gerekmez. İlk model indirmesi gerektirir ama sonrasında tamamen offline.",
            },
            {
                "q": "RAG'ın doğru adım sırası? / Correct order of RAG steps?",
                "options": ["Generate → Retrieve → Augment", "Augment → Generate → Retrieve",
                            "Retrieve → Augment → Generate", "Retrieve → Generate → Augment"],
                "answer": 2,
                "explanation": "**Retrieve** → ilgili belgeler bulunur · **Augment** → prompt zenginleştirilir · **Generate** → LLM cevap üretir. Sıra değişirse RAG çalışmaz.",
            },
            {
                "q": "`if __name__ == '__main__':` ne zaman çalışır? / When does it run?",
                "options": ["Import edildiğinde / When imported",
                            "Doğrudan çalıştırıldığında / When run directly",
                            "Her zaman / Always", "Hiçbir zaman / Never"],
                "answer": 1,
                "explanation": "`python dosya.py` → `__name__ == '__main__'` → **if bloğu çalışır**. `import dosya` → `__name__ == 'dosya'` → **if bloğu çalışmaz**.",
            },
            {
                "q": "`requirements.txt` ne işe yarar? / What is requirements.txt for?",
                "options": ["Proje açıklaması / Project description",
                            "Python sürümü / Python version",
                            "Gerekli paketler / Required packages",
                            "Test sonuçları / Test results"],
                "answer": 2,
                "explanation": "`pip install -r requirements.txt` bu dosyadaki tüm paketleri kurar. Projeyi başka bir ortamda çalıştırmak için şarttır.",
            },
        ],
        "open_questions": [
            {
                "q": "RAG neden doğrudan LLM kullanımından daha doğru sonuçlar verir? / Why is RAG more accurate than plain LLM?",
                "answer_key": "RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan **bağlam** sağlar. LLM kendi eğitim verisine değil, verilen belgelere dayanarak cevap üretir. Bu 'hallucination'ı azaltır — model uyduramaz çünkü cevabın belgede olması gerekir.",
            },
            {
                "q": "Foundry Local'in 1 avantajı ve 1 dezavantajını yaz. / Write 1 advantage and 1 disadvantage.",
                "answer_key": "**Avantaj:** İnternet gerekmez, veri gizliliği sağlar, ücretsiz. **Dezavantaj:** İlk kurulumda ~3 GB indirme gerekir; büyük bulut modellerine (GPT-4 vb.) kıyasla yavaş.",
            },
        ],
    },
    "week2": {
        "title": "Hafta 2 — Embedding & SQLite",
        "questions": [
            {
                "q": "Cosine similarity değer aralığı nedir? / Cosine similarity value range?",
                "options": ["0 ile 100", "-1 ile 1", "0 ile 1", "-∞ ile +∞"],
                "answer": 1,
                "explanation": "cos(θ) matematiksel olarak **-1 ile 1** arasındadır. cos(0°)=1 (aynı yön), cos(90°)=0 (dik), cos(180°)=-1 (zıt). Metin benzerliğinde genellikle 0-1 arasında görülür.",
            },
            {
                "q": "Cosine similarity = 1.0 ne anlama gelir? / What does cosine similarity = 1.0 mean?",
                "options": ["Tamamen zıt / Completely opposite",
                            "Dik açılı / Perpendicular",
                            "Tamamen aynı yönde / Exactly same direction",
                            "Alakasız / Unrelated"],
                "answer": 2,
                "explanation": "1.0 = vektörler **tamamen aynı yönde** = metinlerin anlamları neredeyse identik. Gerçek embedding'lerde 1.0 nadiren görülür; 0.95+ zaten çok benzer sayılır.",
            },
            {
                "q": "SQLite'ın en büyük avantajı? / SQLite's biggest advantage?",
                "options": ["Çok kullanıcı desteği / Multi-user support",
                            "Ayrı sunucu gerekmez / No separate server needed",
                            "En hızlı veritabanıdır / Is the fastest database",
                            "Yalnızca sayısal veri saklar / Only numerical data"],
                "answer": 1,
                "explanation": "SQLite **tek bir .db dosyasında** çalışır. Python'a dahildir, kurulum gerekmez. `sqlite3.connect('file.db')` ile anında bağlanılır. Bu proje için ideal.",
            },
            {
                "q": "RAG'da embedding modeli ne için kullanılır? / Embedding model's role in RAG?",
                "options": ["Cevap üretmek / Generate answers",
                            "Metin → vektör dönüşümü / Text → vector conversion",
                            "Veritabanı sorguları / Database queries",
                            "Web arayüzü / Web interface"],
                "answer": 1,
                "explanation": "Embedding modeli **2 yerde** kullanılır: (1) İngest: belgeler vektöre çevrilerek DB'ye kaydedilir. (2) Sorguda: kullanıcı sorusu vektöre çevrilir ve DB'deki vektörlerle karşılaştırılır.",
            },
            {
                "q": "System prompt ne işe yarar? / What does a system prompt do?",
                "options": ["Kullanıcının sorusunu içerir / Contains user question",
                            "DB bağlantısını yönetir / Manages DB connection",
                            "Modelin davranışını ve rolünü belirler / Defines model behavior and role",
                            "Model indirmesi için kullanılır / Used for model download"],
                "answer": 2,
                "explanation": "System prompt modele **rolünü ve kurallarını** söyler. RAG'da 'sadece bağlamı kullan', 'bilmiyorsan söyle' ve 'kaynak belirt' talimatları buraya yazılır.",
            },
        ],
        "open_questions": [
            {
                "q": "Cosine similarity formülünü yaz ve A·B terimini açıkla. / Write the formula and explain A·B.",
                "answer_key": "**cos(θ) = (A·B) / (|A| × |B|)**\n\n**A·B (nokta çarpım):** Her pozisyondaki elemanları çarpıp topla: Σ(aᵢ × bᵢ)\n\n**|A| (büyüklük):** √(Σaᵢ²) — vektörün uzunluğu\n\nPayda normalizasyon yapar → sonucu -1 ile 1 arasına sıkıştırır.",
            },
            {
                "q": "Embedding neden SQL LIKE aramasından daha iyidir? / Why is embedding better than SQL LIKE search?",
                "answer_key": "**LIKE '%kelime%'** sadece tam kelime eşleştirmesi yapar. 'araba' sorgusu 'otomobil' içeriğiyle eşleşmez.\n\n**Embedding** anlam benzerliğini ölçer — farklı kelimelerle yazılmış aynı anlam bulunabilir. 'car' sorgusu 'automobile' içeriğiyle yüksek benzerlik gösterir.",
            },
        ],
    },
    "week3": {
        "title": "Hafta 3 — Ingest & Retrieval Pipeline",
        "questions": [
            {
                "q": "Belge parçalama (chunking) neden gereklidir? / Why is chunking necessary?",
                "options": ["LLM'ler yalnızca kısa metin işler / LLMs only handle short text",
                            "LLM context window sınırlı, küçük parça daha hassas retrieval sağlar / LLM context window is limited; smaller chunks give more precise retrieval",
                            "SQLite büyük metin saklayamaz / SQLite can't store large text",
                            "Embedding modeli yalnızca tek cümle kabul eder / Embedding model only accepts one sentence"],
                "answer": 1,
                "explanation": "LLM'lerin token limiti var (4K-128K). Büyük belge tümden alınırsa alakasız bilgi context'i doldurur. Küçük chunk → sadece ilgili bilgi → daha doğru cevap.",
            },
            {
                "q": "SQLite'da embedding vektörü nasıl saklanır? / How is an embedding stored in SQLite?",
                "options": ["BLOB binary alanında / In a BLOB binary field",
                            "Her boyut için ayrı INTEGER sütununda / Separate INTEGER column per dimension",
                            "TEXT alanında JSON dizisi olarak / As a JSON array in a TEXT field",
                            "SQLite vektör saklayamaz / SQLite can't store vectors"],
                "answer": 2,
                "explanation": "SQLite'da FLOAT[] tipi yoktur. `json.dumps(vector)` ile listeyi JSON string'e çevirir, TEXT sütununa kaydederiz. Okurken `json.loads()` ile geri listeye döndürürüz.",
            },
            {
                "q": "Retrieval adımında cosine similarity neden kullanılır? / Why cosine similarity in retrieval?",
                "options": ["Hesaplaması en hızlı yöntemdir / Fastest computation method",
                            "Vektör yönü = anlam benzerliği, uzunluktan bağımsız ölçüm sağlar / Vector direction = semantic similarity, independent of length",
                            "SQLite'ın desteklediği tek formüldür / Only formula SQLite supports",
                            "Her zaman 1.0 sonuç verir / Always gives 1.0 result"],
                "answer": 1,
                "explanation": "Cosine benzerliği **yönü** ölçer, uzunluğu değil. Kısa ve uzun iki metin aynı konudan bahsediyorsa cosine yüksek çıkar. Bu özellik RAG retrieval için idealdir.",
            },
            {
                "q": "Ingest pipeline'ında hangi sıra doğrudur? / Correct ingest pipeline order?",
                "options": ["Embed → Chunk → Store / Embed → Chunk → Store",
                            "Store → Chunk → Embed / Store → Chunk → Embed",
                            "Chunk → Embed → Store / Chunk → Embed → Store",
                            "Store → Embed → Chunk / Store → Embed → Chunk"],
                "answer": 2,
                "explanation": "**Chunk** → önce belgeyi parçala. **Embed** → her parçayı vektöre çevir. **Store** → vektör + metin'i SQLite'a kaydet. Sıra değişirse pipeline çalışmaz.",
            },
            {
                "q": "find_top_chunks() fonksiyonu ne döndürür? / What does find_top_chunks() return?",
                "options": ["Tüm chunk'ların listesi / List of all chunks",
                            "Yalnızca en yüksek skorlu tek chunk / Only the single highest-scoring chunk",
                            "Cosine skoruna göre sıralı top-K chunk listesi / Top-K chunks sorted by cosine score",
                            "Embedding vektörlerinin ortalaması / Average of embedding vectors"],
                "answer": 2,
                "explanation": "Fonksiyon tüm chunk'larla cosine hesaplar, azalan sıraya koyar ve ilk top_k öğeyi döndürür. top_k=3 ise 3 en alakalı chunk gelir.",
            },
        ],
        "open_questions": [
            {
                "q": "Overlap neden kullanılır? 50 karakterlik overlap ne anlama gelir? / Why is overlap used? What does 50-char overlap mean?",
                "answer_key": "**Overlap**, ardışık chunk'lar arasında ortak metin bırakır.\n\n50 karakterlik overlap: chunk-1'in son 50 karakteri chunk-2'nin başına eklenir.\n\n**Neden?** Bir cümle iki chunk sınırına denk gelirse ortadan kesilir. Overlap sayesinde bu cümlenin her iki chunk'ta da yer alması sağlanır, context kaybı önlenir.",
            },
            {
                "q": "Büyük bir belge koleksiyonunda (milyonlarca chunk) tüm DB'yi taramak neden verimsizdir? Alternatifi nedir? / Why is full DB scan inefficient for millions of chunks? What's the alternative?",
                "answer_key": "O(N) maliyet: N chunk varsa her sorguda N cosine hesaplanır. N=1M → çok yavaş.\n\n**Alternatifler:**\n- **FAISS (Facebook AI Similarity Search):** Yaklaşık arama ile O(log N) hıza ulaşır\n- **pgvector (PostgreSQL):** Vektör index desteği\n- **Qdrant / Weaviate / Chroma:** Özel vektör DB'leri\n\nBizim projemiz küçük (19 chunk) olduğu için tam tarama yeterli.",
            },
        ],
    },
    "week4": {
        "title": "Hafta 4 — LLM Integration & RAG Pipeline",
        "questions": [
            {
                "q": "Chat modeli ve embedding modeli arasındaki temel fark? / Key difference between chat and embedding model?",
                "options": ["İkisi de aynı şeyi yapar / Both do the same thing",
                            "Chat metin üretir, embedding vektör üretir / Chat generates text, embedding generates vectors",
                            "Embedding modeli daha büyüktür / Embedding model is larger",
                            "Chat modeli GPU gerektirir / Chat model requires GPU"],
                "answer": 1,
                "explanation": "**Chat modeli** (phi-3.5-mini): mesaj listesi alır → metin cevap döndürür. **Embedding modeli** (qwen3-0.6b): tek metin alır → float vektör döndürür. RAG'da ikisi birlikte kullanılır.",
            },
            {
                "q": "RAG pipeline'da 'Augment' adımı ne yapar? / What does the 'Augment' step do in RAG?",
                "options": ["Modeli yeniden eğitir / Retrains the model",
                            "Embedding vektörlerini günceller / Updates embedding vectors",
                            "Retrieved chunk'ları sistem promptuna ekleyerek zenginleştirilmiş prompt oluşturur / Adds retrieved chunks to system prompt to build enriched prompt",
                            "SQLite'ı sorgular / Queries SQLite"],
                "answer": 2,
                "explanation": "Augment = **bağlam oluşturma**. Retrieve edilen chunk'lar alınır, system message veya user prompt içinde context bloğu olarak LLM'e sunulur. LLM bu bağlamı 'bilgi tabanı' gibi kullanır.",
            },
            {
                "q": "RAG'da kaynak gösterimi (source citation) nasıl sağlanır? / How is source citation achieved in RAG?",
                "options": ["Model otomatik olarak yapar / Model does it automatically",
                            "System prompt'a 'kaynak belirt' talimatı eklenir / 'Cite sources' instruction added to system prompt",
                            "SQLite trigger'ları ile / Via SQLite triggers",
                            "Embedding modeli kaynak bilgisi ekler / Embedding model adds source info"],
                "answer": 1,
                "explanation": "System prompt'a `'Her zaman hangi belgeden cevap verdiğini belirt'` talimatı eklenir. Chunk'lara `[Source: filename.txt]` başlığı eklenerek LLM'in belgeyi referans göstermesi kolaylaştırılır.",
            },
            {
                "q": "'Bilinmeyen soru' testi neden önemlidir? / Why is the 'unknown question' test important?",
                "options": ["Model performansını artırır / Improves model performance",
                            "Modelin context dışına çıkıp hallucinate etmediğini doğrular / Verifies model doesn't hallucinate outside context",
                            "SQLite indexini optimize eder / Optimizes SQLite index",
                            "Embedding modelini kalibre eder / Calibrates embedding model"],
                "answer": 1,
                "explanation": "RAG'ın temel vaadi: **sadece belgeden cevap ver**. Bilinmeyen soru testi, system prompt'taki 'bilmiyorsan söyle' talimatının çalışıp çalışmadığını doğrular. Başarılı → model hallucinate etmez.",
            },
            {
                "q": "complete_chat() fonksiyonuna hangi format gönderilir? / What format is sent to complete_chat()?",
                "options": ["Tek bir string / A single string",
                            "role ve content anahtarlı dict listesi / List of dicts with role and content keys",
                            "JSON dosyası / A JSON file",
                            "Numpy array / A numpy array"],
                "answer": 1,
                "explanation": "`[{'role': 'system', 'content': '...'}, {'role': 'user', 'content': '...'}]` formatında mesaj listesi gönderilir. Bu **OpenAI Chat Completions API** standardıdır; Foundry Local da aynı formatı kullanır.",
            },
        ],
        "open_questions": [
            {
                "q": "RAG pipeline'ının 5 adımını sırasıyla yaz ve her birinin görevini açıkla. / Write the 5 RAG pipeline steps in order and explain each.",
                "answer_key": "1. **Chunk**: Belge küçük parçalara bölünür (context window için)\n2. **Embed**: Her chunk + sorgu vektöre çevrilir (anlam benzerliği için)\n3. **Store**: Chunk + vektör SQLite'a kaydedilir (kalıcı depolama)\n4. **Retrieve**: Sorgu vektörü DB ile karşılaştırılır, top-K chunk döner\n5. **Generate**: LLM retrieved chunk'ları bağlam olarak alır, kaynak gösterimi ile cevap üretir",
            },
            {
                "q": "CLI chatbot ile Streamlit chatbot arasındaki farklar nelerdir? İkisinin avantajları? / What are the differences between CLI and Streamlit chatbot?",
                "answer_key": "**CLI Chatbot:**\n- Terminal'de çalışır, `input()` ile soru alır\n- Kurulum gerekmez, sadece Python\n- Konuşma geçmişi `list` içinde tutulur\n- Avantaj: hafif, hızlı, script ile otomatize edilebilir\n\n**Streamlit Chatbot (app.py):**\n- Web tarayıcısında çalışır\n- `st.chat_message()` ile güzel UI\n- `st.session_state` ile state yönetimi\n- Avantaj: kullanıcı dostu, görsel, deploy edilebilir",
            },
        ],
    },
    "week5": {
        "title": "Hafta 5 — Testing & Evaluation",
        "questions": [
            {
                "q": "\"Unanswerable question\" testi neden yapılır? / Why is the \"unanswerable question\" test performed?",
                "options": [
                    "Modelin hızını ölçmek için / To measure model speed",
                    "Embedding boyutunu kontrol etmek için / To check embedding dimensions",
                    "Modelin context dışında hallucinate etmediğini doğrulamak için / To verify the model doesn't hallucinate outside context",
                    "SQLite bağlantısını test etmek için / To test SQLite connection",
                ],
                "answer": 2,
                "explanation": "Unanswerable testi, system prompt'taki 'bilmiyorsan söyle' talimatının çalışıp çalışmadığını doğrular. Başarılı test → model hallucinate etmez, 'I don't have that information' der.",
            },
            {
                "q": "RAG sisteminde \"false negative\" ne anlama gelir? / What does 'false negative' mean in a RAG system?",
                "options": [
                    "Model yanlış kaynak gösteriyor / Model cites the wrong source",
                    "Model alakasız belge döndürüyor / Model returns an irrelevant document",
                    "Cevabı olan bir soru için model 'bilmiyorum' diyor / Model says 'I don't know' for a question that has an answer in the DB",
                    "Model çok uzun cevap üretiyor / Model generates too long an answer",
                ],
                "answer": 2,
                "explanation": "**False negative**: cevap DB'de var ama retrieval bulamıyor veya model cevap vermiyor. Retrieval kalitesini gösterir. Genellikle cosine skor eşiği veya chunk içeriğinin yetersizliğinden kaynaklanır.",
            },
            {
                "q": "Performans testinde tipik olarak en uzun adım hangisidir? / Which step typically takes the longest in a performance test?",
                "options": [
                    "DB'den chunk yükleme / Loading chunks from DB",
                    "Cosine similarity hesabı / Cosine similarity calculation",
                    "LLM ile cevap üretme / Generating answer with LLM",
                    "Sorgu embedding'i / Query embedding",
                ],
                "answer": 2,
                "explanation": "LLM generation tipik olarak toplam sürenin %70-90'ını oluşturur. Embedding ~0.3-1s iken generation 2-30s sürebilir. DB search ise 19 chunk için < 0.001s.",
            },
            {
                "q": "Fonksiyonel test %100 geçmek her zaman mümkün müdür? / Is a 100% functional test pass rate always achievable?",
                "options": [
                    "Evet, doğru prompt ile her zaman / Yes, always with the right prompt",
                    "Hayır, SQLite sınırları engeller / No, SQLite limits prevent it",
                    "Hayır; LLM non-deterministik — aynı test farklı çalışmalarda farklı sonuç verebilir / No; LLM output is non-deterministic — the same test may pass one run and fail another",
                    "Evet, embedding modeli deterministiktir / Yes, the embedding model is deterministic",
                ],
                "answer": 2,
                "explanation": "LLM'ler non-deterministik çalışır (temperature > 0). Aynı soru, aynı context ile farklı cevaplar üretebilir. Bu yüzden testleri birden fazla kez çalıştırmak gerekir.",
            },
            {
                "q": "top_k=1 kullanmak performansı ve kaliteyi nasıl etkiler? / How does top_k=1 affect performance and quality?",
                "options": [
                    "Hem daha hızlı hem daha kaliteli / Both faster and better quality",
                    "Daha hızlı ama potansiyel olarak daha düşük kalite — tek chunk yetmeyebilir / Faster but potentially lower quality — one chunk may not be enough",
                    "Daha yavaş ve daha düşük kalite / Slower and lower quality",
                    "Kalite değişmez, sadece daha az bellek kullanır / Quality unchanged, just less memory",
                ],
                "answer": 1,
                "explanation": "top_k=1: sadece 1 chunk bağlam olarak verilir. LLM'e gönderilen prompt daha kısa → daha hızlı generation. Ama 1 chunk yeterli bilgi içermeyebilir → kalite düşebilir. top_k=3 genellikle denge noktasıdır.",
            },
        ],
        "open_questions": [
            {
                "q": "Bir RAG sistemi için test seti tasarla. En az 3 farklı kategori ve her birinden 1 örnek yaz. / Design a test suite. Write at least 3 categories with 1 example each.",
                "answer_key": "**Örnek kapsamlı test seti:**\n\n1. **Doğrudan tanım** → 'What is RAG?' → cevap 'retriev' içermeli\n2. **Süreç** → 'What are the RAG pipeline steps?' → 'chunk' içermeli\n3. **Konu dışı** → 'What is the capital of France?' → model reddetmeli\n4. **Kenar durum** → '' (boş giriş) → hata vermemeli\n5. **Cross-document** → 'Compare chunking and embedding' → 2 kavramı birleştirmeli",
            },
            {
                "q": "Cevap kalitesi düşükse sorunu bulmak için hangi adımları takip edersin? / If answer quality is poor, what steps do you follow to diagnose?",
                "answer_key": "1. **Retrieved chunk'ları yazdır** — skor 0.5'in altındaysa retrieval yanlış\n2. **System prompt'u kontrol et** — 'ONLY the context' ifadesi var mı?\n3. **Chunk içeriğini kontrol et** — cevap gerçekten DB'de var mı?\n4. **Embedding modelini test et** — iki benzer cümleye skor mantıklı mı?\n5. **top_k'yı artır** — top_k=5 dene, cevap iyileşiyor mu?",
            },
        ],
    },
    "week6": {
        "title": "Hafta 6 — Documentation & Presentation",
        "questions": [
            {
                "q": "Bir README.md'de en kritik bölüm hangisidir? / Which section is most critical in a README.md?",
                "options": [
                    "Proje geçmişi / Project history",
                    "Lisans bilgisi / License information",
                    "Kurulum ve çalıştırma talimatları / Setup and run instructions",
                    "Katkıda bulunanlar / Contributors",
                ],
                "answer": 2,
                "explanation": "Kurulum talimatları olmadan kimse projeyi çalıştıramaz. README'nin birincil amacı budur: birileri projeyi klonladığında ne yapacağını bilsin.",
            },
            {
                "q": "Koda yorum eklerken WHAT yerine WHY yazılmalıdır. Neden? / Why should comments explain WHY rather than WHAT?",
                "options": [
                    "WHAT yorumlar çok yer kaplar / WHAT comments take too much space",
                    "Kod zaten WHAT'ı anlatır; WHY gizli bağlamı verir — neden json.dumps, neden top_k=3 / Code already shows WHAT; WHY gives hidden context — why json.dumps, why top_k=3",
                    "WHAT yorumlar Python'da geçersizdir / WHAT comments are invalid in Python",
                    "WHY daha kısa yazılır / WHY is shorter to write",
                ],
                "answer": 1,
                "explanation": "İyi isimlendirilmiş fonksiyonlar WHAT'ı zaten anlatır. WHY ise koddan okunamayan gizli kısıtları açıklar: neden SQLite'ta JSON string, neden bu threshold, hangi bug'dan dolayı bu workaround.",
            },
            {
                "q": "Proje raporunda 'Sınırlılıklar' bölümü neden önemlidir? / Why is the Limitations section important?",
                "options": [
                    "Projenin zayıf olduğunu gösterir / Shows the project is weak",
                    "Kelime sayısını artırır / Increases word count",
                    "Kullanıcıları yanlış beklentilerden korur; dürüst mühendislik pratiğidir / Protects users from wrong expectations; is honest engineering practice",
                    "Sunum süresini kısaltır / Shortens presentation time",
                ],
                "answer": 2,
                "explanation": "Sınırlılıkları açıklamak: (1) kullanıcıların sistemi yanlış kullanmasını önler, (2) mühendislik dürüstlüğünü gösterir, (3) gelecek çalışma için yol haritası oluşturur.",
            },
            {
                "q": "5 dakikalık demo sunumunda en fazla zaman hangi bölüme ayrılmalıdır? / Which section gets the most time in a 5-minute demo?",
                "options": [
                    "Giriş / Introduction",
                    "Canlı Demo / Live Demo",
                    "Kaynaklar / References",
                    "Ekip tanıtımı / Team introduction",
                ],
                "answer": 1,
                "explanation": "Canlı demo (~2 dakika) en değerli bölümdür. İzleyici sistemi çalışırken görmek ister — teori anlatmak yerine göstermek çok daha ikna edici.",
            },
            {
                "q": "Demo sırasında 'bilinmeyen soru' testini göstermek neden değerlidir? / Why show the unanswerable question test during demo?",
                "options": [
                    "Modelin ne kadar büyük olduğunu gösterir / Shows how large the model is",
                    "İzleyicilere SQLite şemasını açıklar / Explains the SQLite schema",
                    "Güvenilmez cevap yerine 'bilmiyorum' demenin neden daha iyi AI davranışı olduğunu gösterir / Demonstrates why saying 'I don't know' is better AI behavior than an unreliable answer",
                    "Embedding boyutunu doğrular / Verifies the embedding dimensions",
                ],
                "answer": 2,
                "explanation": "RAG'ın temel vaadi: modelin bilmediğini bilmek. 'I don't have that information' cevabı, uydurulmuş bir cevaptan çok daha güvenilirdir. Bu RAG'ın 'responsible AI' yönünü kanıtlar.",
            },
        ],
        "open_questions": [
            {
                "q": "Proje raporunun hangi bölümlerden oluşması gerekir? Her bölüm için 1 cümlelik açıklama yaz. / What sections should a project report contain? Write 1-sentence explanation for each.",
                "answer_key": "**Proje Raporu Bölümleri:**\n\n1. **Özet** — Projenin tamamını 1 paragrafta özetler\n2. **Giriş** — Problemi ve RAG'ı neden seçtiğini açıklar\n3. **Mimari** — Pipeline diyagramını ve 5 adımı anlatır\n4. **Uygulama** — Teknik kararları ve kullanılan teknolojileri açıklar\n5. **Test & Sonuçlar** — Test başarısı ve performans rakamlarını gösterir\n6. **Sınırlılıklar** — Neyin işe yaramadığını dürüstçe açıklar\n7. **Sonuç** — Öğrenilenleri ve gelecek çalışmayı özetler\n8. **Kaynaklar** — Kullanılan belge ve tutorial'ları listeler",
            },
            {
                "q": "Bu summer school projesi boyunca sana en çok şaşırtan şey neydi? Bir sonraki versiyonda neyi farklı yapardın? / What surprised you most? What would you do differently next time?",
                "answer_key": "Bu sorunun tek doğru cevabı yoktur — kendi deneyimini yaz.\n\n**Değerlendirme kriterleri:**\n- Özgün gözlem (1p)\n- Somut iyileştirme önerisi (1p)\n- Dürüst yazım (1p)\n\n**Örnek iyi cevap:** 'En çok şaşırdığım şey Windows encoding sorunlarıydı — cp1254 ile Türkçe karakterler scripti çökertti. Bir sonraki versiyonda FAISS ile vektör indexleme ekler ve daha büyük bir belge koleksiyonu test ederdim.'",
            },
        ],
    },
}

# ── Quiz seçimi ───────────────────────────────────────────────────────────────
aq = st.session_state.get("active_quiz", "week1")

col_sel1, col_sel2, col_sel3, col_sel4 = st.columns(4)
with col_sel1:
    if st.button("📅 H1 — RAG & Foundry", use_container_width=True,
                 type="primary" if aq == "week1" else "secondary"):
        st.session_state["active_quiz"] = "week1"; st.rerun()
with col_sel2:
    if st.button("📅 H2 — Embedding", use_container_width=True,
                 type="primary" if aq == "week2" else "secondary"):
        st.session_state["active_quiz"] = "week2"; st.rerun()
with col_sel3:
    if st.button("📅 H3 — Ingest & Retrieval", use_container_width=True,
                 type="primary" if aq == "week3" else "secondary"):
        st.session_state["active_quiz"] = "week3"; st.rerun()
with col_sel4:
    if st.button("📅 H4 — LLM & Pipeline", use_container_width=True,
                 type="primary" if aq == "week4" else "secondary"):
        st.session_state["active_quiz"] = "week4"; st.rerun()

col_sel5, col_sel6 = st.columns(2)
with col_sel5:
    if st.button("🧪 H5 — Testing & Evaluation", use_container_width=True,
                 type="primary" if aq == "week5" else "secondary"):
        st.session_state["active_quiz"] = "week5"; st.rerun()
with col_sel6:
    if st.button("📋 H6 — Documentation", use_container_width=True,
                 type="primary" if aq == "week6" else "secondary"):
        st.session_state["active_quiz"] = "week6"; st.rerun()

selected = st.session_state.get("active_quiz", "week1")
quiz = QUIZZES[selected]

st.markdown(f"### {quiz['title']}")

# Progress bar
total_q = len(quiz["questions"])
answered = sum(1 for i in range(total_q) if st.session_state.get(f"{selected}_q{i}") is not None)
st.progress(answered / total_q, text=f"{'Cevaplanmış' if TR else 'Answered'}: {answered}/{total_q}")

st.markdown("---")

# ── Bölüm A: Çoktan seçmeli ───────────────────────────────────────────────────
st.subheader("📝 " + ("Bölüm A — Çoktan Seçmeli" if TR else "Section A — Multiple Choice"))

user_answers = {}
for i, q in enumerate(quiz["questions"]):
    st.markdown(f'<div class="q-card"><span class="q-num">{i+1}</span><span class="q-text">{q["q"]}</span></div>', unsafe_allow_html=True)
    user_answers[i] = st.radio(
        "", q["options"],
        key=f"{selected}_q{i}",
        index=None,
        label_visibility="collapsed",
        horizontal=False,
    )
    st.markdown("")

# ── Kontrol et butonu ─────────────────────────────────────────────────────────
if st.button("✅ " + ("Cevapları Kontrol Et" if TR else "Check Answers"),
             use_container_width=True, type="primary"):
    score = 0
    st.markdown("---")
    st.subheader("📊 " + ("Sonuçlar / Results" if TR else "Results"))

    for i, q in enumerate(quiz["questions"]):
        correct = q["options"][q["answer"]]
        user = user_answers.get(i)

        col_res, col_num = st.columns([9, 1])
        with col_num:
            st.markdown(f"<div style='text-align:right; font-size:1.3rem'>{'✅' if user == correct else '❌' if user else '⬜'}</div>", unsafe_allow_html=True)
        with col_res:
            if user == correct:
                st.success(f"**{i+1}.** ✓ " + ("Doğru!" if TR else "Correct!"))
                score += 1
            elif user is None:
                st.warning(f"**{i+1}.** " + ("Cevap verilmedi." if TR else "Not answered.") + f" → **{correct}**")
            else:
                st.error(f"**{i+1}.** ✗ " + ("Yanlış. Doğru cevap: " if TR else "Wrong. Correct: ") + f"**{correct}**")

        with st.expander("💡 " + ("Açıklama" if TR else "Explanation")):
            st.markdown(q["explanation"])

    # Skor kutusu
    st.markdown("---")
    pct = int(score / total_q * 100)

    m1, m2, m3 = st.columns(3)
    m1.metric("Skor / Score", f"{score}/{total_q}")
    m2.metric("Başarı / Success", f"{pct}%")
    m3.metric("Bölüm / Section", "A — MC")

    # Progress
    st.progress(score / total_q)

    if pct == 100:
        st.balloons()
        st.success("🏆 " + ("Mükemmel! 5/5 doğru. Bölüm B'ye geç." if TR else "Perfect! 5/5 correct. Move to Section B."))
    elif pct >= 60:
        st.info("👍 " + (f"İyi iş! {total_q - score} soru yanlış. Açıklamaları kontrol et." if TR else f"Good job! {total_q - score} wrong. Check the explanations."))
    else:
        st.warning("📚 " + ("Biraz daha çalış. Handbook'a bak ve tekrar dene." if TR else "Study a bit more. Check the handbook and try again."))

# ── Bölüm B: Açık uçlu ────────────────────────────────────────────────────────
st.markdown("---")
st.subheader("✍️ " + ("Bölüm B — Açık Uçlu Sorular" if TR else "Section B — Open-Ended Questions"))

if TR:
    st.caption("Cevap anahtarlarını görmek için her sorunun altındaki düğmeye bas.")
else:
    st.caption("Click the button under each question to reveal the answer key.")

for i, oq in enumerate(quiz["open_questions"]):
    st.markdown(f'<div class="open-q">{i+1}. {oq["q"]}</div>', unsafe_allow_html=True)
    st.text_area(
        "Cevabınız / Your answer:" if TR else "Your answer:",
        key=f"{selected}_open{i}",
        height=110,
        placeholder="Buraya yaz / Write here...",
        label_visibility="collapsed",
    )
    with st.expander("🔑 " + ("Cevap Anahtarı / Answer Key" if TR else "Answer Key")):
        st.markdown(f'<div class="answer-key">{oq["answer_key"]}</div>', unsafe_allow_html=True)
    st.markdown("")

# ── Reset ─────────────────────────────────────────────────────────────────────
st.markdown("---")
col_r1, col_r2 = st.columns([3, 1])
with col_r2:
    if st.button("🔄 " + ("Sıfırla" if TR else "Reset"), use_container_width=True):
        for key in list(st.session_state.keys()):
            if key.startswith(f"{selected}_"):
                del st.session_state[key]
        st.rerun()
with col_r1:
    st.caption(f"📁 Tam cevap anahtarı / Full answer key: `tests/answers/{selected}_answers.md`")
