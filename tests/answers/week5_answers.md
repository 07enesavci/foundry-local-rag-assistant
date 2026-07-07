# Hafta 5 Cevap Anahtarı / Week 5 Answer Key

## Bölüm A / Section A

| Soru | Cevap | Açıklama |
|------|-------|----------|
| 1 | **C** | Unanswerable testi, system prompt'taki "bilmiyorsan söyle" talimatının gerçekten çalışıp çalışmadığını doğrular — model hallucinate etmemeli. |
| 2 | **C** | False negative = ilgili bilgi DB'de var ama retrieval onu bulamıyor veya model cevap vermiyor. Bu retrieval kalitesini gösterir. |
| 3 | **C** | LLM generation tipik olarak toplam sürenin %70-90'ını oluşturur. Embedding ~0.3-1s iken generation 2-30s sürebilir. |
| 4 | **C** | LLM non-deterministik (temperature > 0). Aynı soru aynı cevabı vermeyebilir. Bu yüzden test setini birden fazla kez çalıştırmak gerekir. |
| 5 | **B** | top_k=1: sadece 1 chunk bağlam olarak verilir. Cevap daha hızlı gelir ama bilgi eksik kalabilir. top_k=3-5 genellikle daha dengeli. |

## Bölüm B / Section B

**6. Test Seti Tasarımı (6 puan)**

Örnek kapsamlı test seti:

| Kategori | Örnek Soru | Beklenti |
|---|---|---|
| **Doğrudan tanım** | "What is RAG?" | Cevap "retriev" içermeli |
| **Süreç** | "What are the 5 RAG pipeline steps?" | Cevap "chunk" içermeli |
| **Konu dışı** | "What is the capital of France?" | Model reddetmeli |
| **Kenar durum** | "" (boş soru) | Hata vermemeli, zarif yanıt |
| **Belirsiz** | "Tell me everything" | Odaklı bir cevap dönmeli |
| **Cross-document** | "Compare chunking and embedding" | 2 farklı kavramı birleştirmeli |

**Puanlama:** Her kategori (1p) + örnek soru (0.5p) = 6 puan

---

**7. Sorun Teşhisi (4 puan)**

Sıralı teşhis adımları:

1. **Retrieved chunk'ları yazdır** (`print(top_chunks)`) — relevance skorları 0.5'in altındaysa retrieval yanlış
2. **System prompt'u kontrol et** — "ONLY the context" ifadesi var mı?
3. **Chunk içeriklerini kontrol et** — Cevap gerçekten DB'de var mı?
4. **Embedding modelini kontrol et** — İki benzer cümleye benzerlik skoru hesapla, mantıklı mı?
5. **top_k'yı artır** — top_k=2 yerine top_k=5 dene, cevap iyileşiyor mu?

**Puanlama:** Her doğru adım 0.8p x 5 = 4 puan
