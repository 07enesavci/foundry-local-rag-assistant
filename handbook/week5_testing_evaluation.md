# Hafta 5: Testing & Evaluation / Week 5: Testing & Evaluation

> **TR:** Bu bölümde RAG pipeline'ını sistematik olarak test ediyoruz ve performansını ölçüyoruz.
> **EN:** In this section we systematically test the RAG pipeline and measure its performance.

---

## 1. Neden Test? / Why Test?

RAG sistemlerinde üç temel başarısızlık modu vardır:

| Mod | Açıklama | Belirti |
|---|---|---|
| **False Positive** | Alakasız belge retrieved | Yanlış cevap, yanlış kaynak |
| **False Negative** | İlgili belge kaçırıldı | "Bilmiyorum" — belge DB'de var |
| **Hallucination** | Model context dışına çıktı | Gerçek olmayan bilgi, uydurma kaynak |

**Çözüm:** Her kategori için test senaryoları yaz.

---

## 2. Fonksiyonel Test / Functional Testing

### 2.1 Test Kategorileri

**A) Cevaplanabilir Sorular / Answerable Questions**
- Cevabı DB'de kesinlikle olan sorular
- Beklenti: cevap ilgili anahtar kelimeyi içersin
- Kontrol: `keyword in answer.lower()`

**B) Cevaplanamaz Sorular / Unanswerable Questions**
- Cevabı DB'de OLMAYAN sorular
- Beklenti: model "I don't have that information" desin
- Kontrol: refusal cümlesi tespit edilsin

```python
UNANSWERABLE_SIGNALS = [
    "don't have",
    "not in",
    "not found",
    "no information",
    "cannot find",
]

refused = any(s in answer.lower() for s in UNANSWERABLE_SIGNALS)
```

### 2.2 Kapsamlı Test Seti

İyi bir test seti şunları içerir:

```
[Cevaplanabilir / Answerable]
- Doğrudan tanım soruları: "What is RAG?"
- Nasıl/Why soruları: "Why use cosine similarity?"
- Karşılaştırma soruları: "Difference between chat and embedding model?"
- Süreç soruları: "What are the RAG pipeline steps?"

[Cevaplanamaz / Unanswerable]
- Konu dışı: hava durumu, coğrafya, tarih
- Bilinmeyen kişi/olay: "Who is John Smith?"
- Sayısal olmayan: "What is 2+2?"
```

### 2.3 Başarı Kriteri / Success Criteria

| Kategori | Beklenen |
|---|---|
| Cevaplanabilir | ≥ 80% anahtar kelime bulundu |
| Cevaplanamaz | ≥ 90% red cevabı |
| Genel | ≥ 85% toplam başarı |

---

## 3. Performans Testi / Performance Testing

### 3.1 Ölçüm Adımları

```python
# Adım 1: Embedding süresi
t0 = time.time()
q_vec = emb_client.generate_embedding(query).data[0].embedding
t_embed = time.time() - t0   # genellikle 0.1-1.0s

# Adım 2: DB arama süresi
t1 = time.time()
top_chunks = find_top_chunks(q_vec, all_chunks)
t_search = time.time() - t1  # 19 chunk için < 0.001s

# Adım 3: Üretim süresi
t2 = time.time()
answer = chat_client.complete_chat(messages)
t_gen = time.time() - t2     # genellikle 2-30s
```

### 3.2 Tipik Dağılım

```
Embedding :  ████░░░░░░░░░░░░░░░░  ~10-20%
Search    :  █░░░░░░░░░░░░░░░░░░░  < 1%
Generate  :  █████████████████░░░  ~75-90%
```

### 3.3 Optimizasyon Yöntemleri / Optimization Methods

**1. Embedding Cache**
```python
# Sorgu embedding'ini cache'le
import functools

@functools.lru_cache(maxsize=128)
def cached_embed(query: str) -> list:
    return emb_client.generate_embedding(query).data[0].embedding
```

**2. top_k Azaltma**
```python
# top_k=5 → top_k=2: daha az context → daha kısa prompt → daha hızlı generation
chunks = find_top_chunks(q_vec, db, top_k=2)
```

**3. Model Boyutu**
- `phi-3.5-mini` (3.8B) → daha hızlı, biraz daha az kaliteli
- İlk yüklemeden sonra model RAM'de kalır, tekrar yüklenmez

---

## 4. Hata Ayıklama / Debugging

### Yaygın Sorunlar

| Sorun | Olası Neden | Çözüm |
|---|---|---|
| Model "I don't know" diyor ama cevap DB'de var | Retrieval yanlış çalışıyor | `retrieve()` fonksiyonunu test et, top chunks'ı yazdır |
| Model hallucinate ediyor | System prompt yetersiz | "ONLY the context" vurgusunu güçlendir |
| Çok yavaş yanıt | top_k çok yüksek, chunk çok büyük | top_k azalt, chunk_size küçült |
| DB boş | `02_rag_pipeline.py` çalıştırılmadı | `python exercises/week4/02_rag_pipeline.py` |

### Debug: Retrieved Chunk'ları Yazdır

```python
top = retrieve(emb_client, query, chunks, top_k=3)
for i, c in enumerate(top, 1):
    print(f"{i}. [{c['score']:.3f}] {c['source']}: {c['content'][:80]}")
```

Skor 0.5'in altındaysa → DB'de ilgili içerik yok → retrieval sorun değil, içerik sorunu.

---

## Hafta 5 Kontrol Listesi / Week 5 Checklist

- [ ] `01_functional_test.py` — tüm answerable sorular PASS
- [ ] `01_functional_test.py` — tüm unanswerable sorular PASS
- [ ] Başarısız testleri analiz ettim — neden başarısız?
- [ ] System prompt'u ayarladım
- [ ] `02_performance_test.py` — 5 sorgunun ortalama süresi ölçüldü
- [ ] Hangi adımın en uzun sürdüğünü biliyorum (embed vs generate)
- [ ] En az 1 optimizasyon uyguladım

## Hafta 5 Tekrar Soruları / Week 5 Review Questions

1. Bir RAG sisteminde "false negative" ne anlama gelir? Nasıl test edilir?
2. Cosine similarity skoru 0.3 olan bir chunk retrieval'a dahil edilmeli mi?
3. System prompt'un "bilinmeyen sorular" üzerindeki etkisi nedir?
4. Embedding adımı veya generation adımı daha yavaşsa ne yaparsın?
5. 1 milyon chunk'lık bir DB'de performans nasıl arttırılır?
