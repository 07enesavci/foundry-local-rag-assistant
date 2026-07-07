# Hafta 3: Ingest & Retrieval Pipeline / Week 3: Ingest & Retrieval Pipeline

> **TR:** Bu bölüm bilgi tabanının nasıl oluşturulduğunu ve sorgu anında ilgili belgelerin nasıl bulunduğunu açıklar.
> **EN:** This section explains how the knowledge base is built and how relevant documents are found at query time.

---

## 1. Belge Parçalama / Document Chunking

### Neden Parçalama? / Why Chunk?

LLM'lerin **context window** sınırı vardır (4K–128K token). Tüm belgeyi context'e koymak yerine, sadece soruyla ilgili parçaları seçmek:

- Daha az token → daha hızlı ve ucuz
- Alakasız bilgi yoksa → model daha odaklı cevap verir
- Retrieval daha hassas → küçük parçalar arasında daha iyi skor farkı oluşur

### Parçalama Stratejileri / Chunking Strategies

| Strateji | Yöntem | Avantaj | Dezavantaj |
|---|---|---|---|
| Paragraf | `\n\n` ile böl | Anlam bütünlüğü | Farklı uzunluklar |
| Boyut (400c) | Karakter limiti | Tutarlı boyut | Cümle kesilebilir |
| Cümle (3'er) | `.` ile böl | Dilbilgisel netlik | Bağlam kaybi olabilir |
| Overlap | Parçalar arası örtüşme | Sınır kaybını önler | Veri tekrarı |

### Projemizdeki Yaklaşım / Our Project's Approach

`src/ingest.py` → `split_into_chunks()` fonksiyonu:

```python
def split_into_chunks(text: str, chunk_size: int = 400) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""
    for para in paragraphs:
        if len(current) + len(para) + 2 <= chunk_size:
            current = (current + "\n\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            current = para
    if current:
        chunks.append(current)
    return chunks
```

**Mantık / Logic:**
1. Metni önce paragraflara böl
2. Her paragrafı mevcut chunk'a ekle (sığıyorsa)
3. Sığmıyorsa mevcut chunk'ı kaydet, yeni başla
4. Maksimum boyut: 400 karakter

---

## 2. Embedding Üretme & Saklama / Generating & Storing Embeddings

### Ingest Pipeline Akışı / Ingest Pipeline Flow

```
docs/*.txt
    ↓  read_documents()
[{source, content}, ...]
    ↓  split_into_chunks()
[chunk1, chunk2, chunk3, ...]
    ↓  emb_client.generate_embedding(chunk)
[[0.82, 0.11, ...], ...]
    ↓  json.dumps() + sqlite INSERT
SQLite (knowledge.db — chunks tablosu)
```

### SQLite Şeması / SQLite Schema

```sql
CREATE TABLE chunks (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    source    TEXT NOT NULL,      -- Kaynak dosya adı / Source filename
    chunk_idx INTEGER NOT NULL,   -- Sıra numarası / Order index
    content   TEXT NOT NULL,      -- Ham metin / Raw text
    embedding TEXT NOT NULL       -- JSON float listesi / JSON float list
);
```

### Neden JSON? / Why JSON for Embeddings?

SQLite'da `FLOAT[]` veri tipi yoktur. Alternatifleri:

| Yöntem | Avantaj | Dezavantaj |
|---|---|---|
| `json.dumps(vec)` ← **biz** | Okunabilir, taşınabilir | TEXT boyutu büyük |
| BLOB binary | Küçük boyut | Okunaksız, platform bağımlı |
| Her boyut ayrı sütun | SQL sorgulama kolay | 512 sütun! |

```python
import json

# Kaydet / Store
embedding = resp.data[0].embedding   # list[float]
json_str  = json.dumps(embedding)    # "[0.82, 0.11, ...]"
conn.execute("INSERT INTO chunks (..., embedding) VALUES (?,?,?,?)",
             (source, idx, chunk, json_str))

# Oku / Read
json_str  = row[4]                   # TEXT sütundan
embedding = json.loads(json_str)     # list[float]
```

---

## 3. Retrieval Fonksiyonu / Retrieval Function

### Adımlar / Steps

```
Kullanıcı sorusu / User question
    ↓  emb_client.generate_embedding(query)
query_vec: list[float]
    ↓  Tüm chunk vektörlerini DB'den yükle
all_chunks: [{content, embedding, source}, ...]
    ↓  cosine_similarity(query_vec, chunk_vec) — her chunk için
scored: [{..., score: 0.92}, ...]
    ↓  sort descending + slice [:top_k]
top_chunks: [{content, source, score}, ...]  ← LLM'e gidecek
```

### Cosine Similarity (Hatırlatma / Reminder)

```python
import math

def cosine_similarity(a, b):
    dot   = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x**2 for x in a))
    mag_b = math.sqrt(sum(x**2 for x in b))
    return dot / (mag_a * mag_b) if mag_a and mag_b else 0.0
```

### Referans Uygulama / Reference Implementation

`src/retrieval.py` → `find_relevant_chunks()` — NumPy ile optimize edilmiş versiyon:

```python
import numpy as np

def cosine_similarity(a, b):
    va, vb = np.array(a, dtype=np.float32), np.array(b, dtype=np.float32)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))
```

### Skor Yorumlama / Score Interpretation

| Skor | Anlam |
|---|---|
| 0.90+ | Çok yüksek benzerlik — kesinlikle ilgili |
| 0.75-0.90 | Yüksek — büyük ihtimalle ilgili |
| 0.50-0.75 | Orta — konu yakın ama tam değil |
| 0.50- | Düşük — muhtemelen alakasız |

---

## Hafta 3 Kontrol Listesi / Week 3 Checklist

- [ ] 3 farklı chunking stratejisini denedim ve karşılaştırdım
- [ ] `02_embed_and_store.py` tamamlandı — SQLite'ta vektörler var
- [ ] `03_retrieval_function.py` tamamlandı — top-3 chunk dönüyor
- [ ] `src/ingest.py` ve `src/retrieval.py` kaynak kodunu okudum
- [ ] Overlap'ın neden önemli olduğunu açıklayabilirim
- [ ] Büyük veride (1M+ chunk) tam taramanın neden verimsiz olduğunu biliyorum

## Hafta 3 Tekrar Soruları / Week 3 Review Questions

1. Chunk boyutunu 100'e düşürürsen ne olur? 2000'e çıkarırsan?
2. Aynı metin iki farklı chunk'a girerse (overlap) cosine hesabı nasıl etkilenir?
3. `json.loads()` yerine direkt `row[4]` kullansan ne hata alırsın?
4. `find_top_chunks(query_vec, db, top_k=0)` ne döndürür?
