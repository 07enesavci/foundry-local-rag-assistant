# Hafta 2 Quiz / Week 2 Quiz

**Süre / Time:** 25 dakika / minutes  
**Toplam / Total:** 20 puan / points

---

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice (10 puan / points)

**1.** Cosine similarity değeri kaç ile kaç arasındadır? / Between which values does cosine similarity range?

- [ ] a) 0 ile 100 / 0 to 100
- [ ] b) -1 ile 1
- [ ] c) 0 ile 1
- [ ] d) -∞ ile +∞

---

**2.** İki vektörün cosine similarity değeri 1.0 ise ne anlama gelir?  
If cosine similarity of two vectors is 1.0, what does it mean?

- [ ] a) Vektörler tamamen zıt / Vectors are completely opposite
- [ ] b) Vektörler dik açılı / Vectors are perpendicular
- [ ] c) Vektörler tamamen aynı yönde / Vectors are in exactly the same direction
- [ ] d) Vektörler ilgisiz / Vectors are unrelated

---

**3.** SQLite'ın en büyük avantajı nedir? / What is SQLite's biggest advantage?

- [ ] a) Çok kullanıcı destekler / Supports many concurrent users
- [ ] b) Ayrı sunucu gerektirmez / Requires no separate server
- [ ] c) En hızlı veritabanıdır / Is the fastest database
- [ ] d) Yalnızca sayısal veri saklar / Stores only numerical data

---

**4.** RAG'da embedding modeli ne için kullanılır? / What is the embedding model used for in RAG?

- [ ] a) Cevap üretmek / Generating answers
- [ ] b) Metin ve sorguları vektöre dönüştürmek / Converting text and queries to vectors
- [ ] c) Veritabanı sorguları için / For database queries
- [ ] d) Kullanıcı arayüzü için / For user interface

---

**5.** System prompt ne işe yarar? / What does a system prompt do?

- [ ] a) Kullanıcının sorusunu içerir / Contains the user's question
- [ ] b) Veritabanı bağlantısını yönetir / Manages database connection
- [ ] c) Modelin davranışını ve rolünü belirler / Defines the model's behavior and role
- [ ] d) Model indirmesi için kullanılır / Used for model download

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended (10 puan / points)

**6.** (3 puan) Cosine similarity formülünü yaz ve her terimi açıkla.  
Write the cosine similarity formula and explain each term.

_Formül / Formula:_

_A · B (nokta çarpım / dot product):_

_|A| (büyüklük / magnitude):_

_Sonucun yorumu / Interpretation of result:_

---

**7.** (2 puan) Embedding neden düz metin aramasından (SQL `LIKE '%keyword%'`) daha iyidir?  
Why is embedding better than plain text search (`LIKE '%keyword%'`)?

_Cevabınız / Your answer:_

---

**8.** (2 puan) Bu SQL sorgusunun ne yaptığını açıkla:  
Explain what this SQL query does:

```sql
SELECT content FROM documents
WHERE source = 'rag_explained.txt'
ORDER BY chunk_idx;
```

_Cevabınız / Your answer:_

---

**9.** (1 puan) Aşağıdaki prompt daha iyi bir cevap almak için nasıl iyileştirilebilir?  
How can the prompt below be improved to get a better answer?

```python
messages = [{"role": "user", "content": "Tell me about AI"}]
```

_Cevabınız / Your answer:_

---

**10.** (2 puan) Neden embedding vektörü olarak 3 sayı yeterli olmaz, gerçekte binlerce boyut kullanılır?  
Why aren't 3 numbers enough as an embedding vector; why are thousands of dimensions used?

_Cevabınız / Your answer:_
