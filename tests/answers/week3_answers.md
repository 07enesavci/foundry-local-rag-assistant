# Hafta 3 Cevap Anahtarı / Week 3 Answer Key

## Bölüm A / Section A

| Soru | Cevap | Açıklama |
|------|-------|----------|
| 1 | **B** | LLM'lerin token limiti var (4K-128K). Büyük belge tümden alınırsa alakasız bilgi context'i doldurur, küçük chunk sadece ilgili bilgiyi getirir. |
| 2 | **C** | SQLite'da FLOAT[] tipi yoktur. `json.dumps(vector)` ile liste JSON string'e, `json.loads()` ile geri listeye dönüştürülür. |
| 3 | **B** | Cosine benzerliği vektör **yönünü** ölçer, uzunluğu değil. Kısa ve uzun iki metin aynı konuysa cosine yüksek çıkar — RAG retrieval için ideal. |
| 4 | **C** | Önce **Chunk** (belgeyi böl), sonra **Embed** (vektöre çevir), son olarak **Store** (SQLite'a kaydet). Sıra değişirse pipeline çalışmaz. |
| 5 | **C** | Tüm chunk'larla cosine hesaplanır, azalan sıraya konur, `[:top_k]` ile ilk 3 döndürülür. |

## Bölüm B / Section B

**6. Overlap (3 puan)**

Overlap, ardışık chunk'lar arasında ortak metin bırakır.

- 50 karakterlik overlap: chunk-1'in son 50 karakteri chunk-2'nin başına eklenir
- **Neden önemli:** Bir cümle iki chunk sınırına denk gelirse ortadan kesilir. Overlap sayesinde bu cümle her iki chunk'ta da yer alır, context kaybı önlenir
- **Örnek:** "Python dinamik tiplidir. Bu özellik..." — "Bu özellik" bağlam gerektiriyorsa, bir önceki chunk'tan "Python dinamik tiplidir" bilgisi overlap ile aktarılır

**Puanlama:** Tanım (1p) + örnek/açıklama (1p) + bağlam kaybı önleme (1p)

---

**7. Büyük Koleksiyon Verimsizliği (3 puan)**

**Neden verimsiz:**
- O(N) maliyet: N chunk varsa her sorguda N cosine hesaplanır
- N = 1.000.000 → sorgu başına ~1M işlem → saniyeler mertebesinde gecikme

**Alternatif 1: FAISS (Facebook AI Similarity Search)**
- Yaklaşık en yakın komşu (ANN) araması ile O(log N) hıza ulaşır
- Büyük vektör koleksiyonları için en yaygın çözüm

**Alternatif 2: pgvector / Qdrant / Chroma / Weaviate**
- Vektör index'i destekleyen özel veritabanları
- PostgreSQL için pgvector eklentisi

**Not:** Bizim projemiz 19 chunk ile küçük — tam tarama yeterli ve anlaşılır

**Puanlama:** Neden verimsiz açıklandı (1p) + Alternatif 1 (1p) + Alternatif 2 (1p)
