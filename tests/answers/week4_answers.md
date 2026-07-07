# Hafta 4 Cevap Anahtarı / Week 4 Answer Key

## Bölüm A / Section A

| Soru | Cevap | Açıklama |
|------|-------|----------|
| 1 | **B** | Chat modeli (phi-3.5-mini) → mesaj listesi alır, metin üretir. Embedding modeli (qwen3-0.6b) → metin alır, float vektör döndürür. |
| 2 | **C** | Augment = bağlam oluşturma. Retrieved chunk'lar alınır, system message veya user prompt'a context bloğu olarak eklenerek LLM'e sunulur. |
| 3 | **B** | System prompt'a `"Always cite the source document"` talimatı eklenir. Chunk'lara `[Source: filename]` başlığı eklenerek LLM'in belgeyi referans göstermesi kolaylaştırılır. |
| 4 | **B** | Bilinmeyen soru testi, system prompt'taki "bilmiyorsan söyle" talimatının çalıştığını doğrular. Başarılı test → model hallucinate etmez. |
| 5 | **B** | OpenAI Chat Completions API standardı: `[{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]` formatında mesaj listesi. |

## Bölüm B / Section B

**6. RAG Pipeline 5 Adım (5 puan)**

1. **Chunk**: Belge küçük parçalara bölünür — LLM context window sınırı için
2. **Embed**: Her chunk ve kullanıcı sorusu vektöre çevrilir — anlam benzerliği ölçmek için
3. **Store**: Chunk metni + vektörü SQLite'a kaydedilir — kalıcı depolama için
4. **Retrieve**: Sorgu vektörü ile DB vektörleri karşılaştırılır, top-K chunk döner — ilgili bilgiyi bulmak için
5. **Generate**: LLM retrieved chunk'ları bağlam olarak alır, kaynak göstererek cevap üretir — kullanıcıya doğru cevap vermek için

**Puanlama:** Her adım için 1 puan (adı + görevi doğruysa)

---

**7. CLI vs Streamlit (4 puan)**

**CLI Chatbot:**
- Avantaj: Kurulum gerekmez, sadece Python; betik ile otomatize edilebilir; debug kolay
- Dezavantaj: Görsel arayüz yok; sohbet geçmişi görünmez; kullanıcı dostu değil

**Streamlit Chatbot:**
- Avantaj: Görsel web arayüzü; `st.chat_message()` ile sohbet baloncukları; `st.session_state` ile geçmiş; deploy edilebilir
- Dezavantaj: Streamlit kurulumu gerekir; her değişkende sayfa yenilenir; state yönetimi karmaşıklaşabilir

**Puanlama:** CLI avantaj (1p) + CLI dezavantaj (1p) + Streamlit avantaj (1p) + Streamlit dezavantaj (1p)
