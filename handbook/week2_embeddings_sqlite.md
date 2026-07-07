# Hafta 2: Embedding & SQLite / Week 2: Embeddings & SQLite

## Embedding Nedir? / What is an Embedding?

**TR:** Embedding, metni sayısal bir vektöre dönüştürür.
Anlamca benzer metinler → birbirine yakın vektörler.
Bu sayede bilgisayar "anlam benzerliğini" ölçebilir.

**EN:** An embedding converts text into a numerical vector.
Semantically similar texts → nearby vectors.
This allows computers to measure "semantic similarity."

```
"Python programlama dilidir"   --> [0.82, 0.11, 0.34, ...]  <- Birbirine yakın
"Python is a programming lang" --> [0.79, 0.13, 0.31, ...]  <- Close to each other

"Pizza çok lezzetli"           --> [0.02, 0.91, 0.55, ...]  <- Uzak / Far away
```

**Neden 512 veya 1536 boyut? / Why 512 or 1536 dimensions?**
Az boyut → az anlam → yanlış eşleşme.
Çok boyut → zengin anlam → doğru eşleşme (ama daha fazla hesaplama).

---

## Cosine Similarity

**Formül / Formula:**

```
            A * B
cos(θ) = -----------
           |A| x |B|
```

**Adım adım / Step by step:**

```python
# A = [1, 0]   B = [1, 0]  (aynı yön / same direction)

# Adım 1: Nokta çarpım / Dot product
dot = (1*1) + (0*0) = 1

# Adım 2: Büyüklükler / Magnitudes
|A| = sqrt(1^2 + 0^2) = 1.0
|B| = sqrt(1^2 + 0^2) = 1.0

# Adım 3: Sonuç / Result
cos = 1 / (1.0 * 1.0) = 1.0   --> Tamamen aynı / Completely identical
```

**Değer Aralığı / Value Range:**

| Değer / Value | Anlam / Meaning |
|---------------|----------------|
| 1.0 | Tamamen aynı anlam / Exactly same meaning |
| 0.9+ | Çok benzer / Very similar |
| 0.7+ | Benzer / Similar |
| 0.5- | Alakasız / Unrelated |
| 0.0 | Hiç ilgisi yok / No relation |
| -1.0 | Zıt anlam / Opposite meaning |

---

## SQLite Neden? / Why SQLite?

**TR:** SQLite, sunucu gerektirmeyen dosya tabanlı bir veritabanıdır.
Python'a dahildir (kurulum gerekmez) ve tek bir `.db` dosyasında çalışır.

**EN:** SQLite is a serverless, file-based database.
It's built into Python (no installation needed) and works from a single `.db` file.

| Özellik / Feature | SQLite | PostgreSQL |
|-------------------|--------|-----------|
| Kurulum / Setup | Yok / None | Sunucu gerekli / Server required |
| Dosya | Tek .db dosyası | Dizin yapısı |
| Bağlantı | `sqlite3.connect("file.db")` | Host + port + auth |
| Hız (küçük veri) | Çok hızlı / Very fast | Yeterli / Sufficient |
| Çevrimdışı | Evet / Yes | Evet / Yes |

**Bu projede SQLite şeması / SQLite schema in this project:**

```sql
CREATE TABLE documents (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    source    TEXT    NOT NULL,   -- dosya adı / filename
    chunk_idx INTEGER NOT NULL,   -- parça sırası / chunk order
    content   TEXT    NOT NULL,   -- metin içeriği / text content
    embedding TEXT    NOT NULL    -- JSON vektör / JSON vector
);
```

---

## Embedding ile Arama Akışı / Search Flow with Embeddings

```python
# 1. Sorguyu embed et / Embed the query
query = "Python nedir?"
resp = emb_client.generate_embedding(query)
query_vec = resp.data[0].embedding   # [0.82, 0.11, 0.34, ...]

# 2. Tüm chunk'ları al / Get all chunks from DB
chunks = get_all_chunks()   # [(id, source, content, embedding), ...]

# 3. Her chunk ile benzerlik hesapla / Compute similarity with each chunk
scored = []
for chunk in chunks:
    score = cosine_similarity(query_vec, chunk["embedding"])
    scored.append({**chunk, "score": score})

# 4. En yüksek skoru seç / Select highest scores
top_3 = sorted(scored, key=lambda x: x["score"], reverse=True)[:3]
```

---

## Prompt Engineering Temelleri / Prompt Engineering Basics

**System Prompt:** Modele rolünü söyler / Tells the model its role
**User Prompt:** Kullanıcının sorusunu içerir / Contains the user's question

```python
messages = [
    {
        "role": "system",
        "content": (
            "Sen yardımcı bir AI asistansın. "
            "Cevaplarını SADECE verilen bağlamdan ver. "
            "Bilmiyorsan 'Bilmiyorum' de."
        )
    },
    {
        "role": "user",
        "content": f"Bağlam:\n{context}\n\nSoru: {question}"
    }
]
response = client.complete_chat(messages)
```

**İyi Prompt İlkeleri / Good Prompt Principles:**
1. Net talimatlar ver / Give clear instructions
2. Bağlam sağla / Provide context
3. Bilmiyorsa söylemesini iste / Ask it to say if it doesn't know
4. Kaynak göstermesini iste / Ask it to cite sources
5. Format belirt / Specify output format

---

## Egzersizler / Exercises

| Dosya | Konu | Süre |
|-------|------|------|
| `exercises/week2/01_embedding_demo.py` | Benzerlik matrisi | 15 dk |
| `exercises/week2/02_cosine_similarity.py` | Sıfırdan uygulama | 20 dk |
| `exercises/week2/03_sqlite_sandbox.py` | SQL pratiği | 15 dk |
| `exercises/week2/04_prompt_engineering.py` | Prompt deneyleri | 25 dk |

---

## Hafta 2 Kontrol Listesi / Week 2 Checklist

- [ ] Cosine similarity formülünü elle hesaplayabildim
- [ ] Embedding'in anlam benzerliğini ölçtüğünü anladım
- [ ] SQLite'ta tablo oluşturabiliyorum
- [ ] System prompt ile user prompt arasındaki farkı biliyorum
- [ ] RAG'da hangi adımda embedding kullanıldığını açıklayabiliyorum

---

## Hafta 2 Özet Soruları / Week 2 Review Questions

1. Cosine similarity neden -1 ile 1 arasındadır?
2. SQLite'ı bir sunucuya ihtiyaç duymadan kullanabilmemizin sebebi nedir?
3. System prompt ile User prompt arasındaki fark nedir?
4. Embedding modeli RAG'da hangi iki durumda kullanılır?
5. `json.dumps([0.8, 0.2, 0.1])` ne döndürür ve neden?
