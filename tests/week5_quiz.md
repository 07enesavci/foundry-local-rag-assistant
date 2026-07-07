# Hafta 5 Quiz / Week 5 Quiz — Testing & Evaluation

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice

**1.** "Unanswerable question" testi neden yapılır?
*Why is the "unanswerable question" test performed?*

- A) Modelin hızını ölçmek için / To measure model speed
- B) Embedding boyutunu kontrol etmek için / To check embedding dimensions
- C) Modelin context dışında hallucinate etmediğini doğrulamak için / To verify the model doesn't hallucinate outside context
- D) SQLite bağlantısını test etmek için / To test SQLite connection

---

**2.** RAG sisteminde "false negative" ne anlama gelir?
*What does "false negative" mean in a RAG system?*

- A) Model yanlış kaynak gösteriyor / Model cites the wrong source
- B) Model alakasız belge döndürüyor / Model returns an irrelevant document
- C) Cevabı olan bir soru için model "bilmiyorum" diyor / Model says "I don't know" for a question that has an answer in the DB
- D) Model çok uzun cevap üretiyor / Model generates too long an answer

---

**3.** Performans testinde tipik olarak en uzun adım hangisidir?
*Which step typically takes the longest in a performance test?*

- A) DB'den chunk yükleme / Loading chunks from DB
- B) Cosine similarity hesabı / Cosine similarity calculation
- C) LLM ile cevap üretme / Generating answer with LLM
- D) Sorgu embedding'i / Query embedding

---

**4.** Fonksiyonel test %100 geçmek her zaman mümkün müdür?
*Is a 100% functional test pass rate always achievable?*

- A) Evet, doğru prompt ile her zaman / Yes, always with the right prompt
- B) Hayır, SQLite sınırları engeller / No, SQLite limits prevent it
- C) Hayır; modelin üretim davranışı deterministik değil, cevap her seferinde farklı olabilir / No; LLM output is non-deterministic, so the same test may pass one run and fail another
- D) Evet, embedding modeli deterministiktir / Yes, the embedding model is deterministic

---

**5.** `top_k=1` kullanmak performansı ve kaliteyi nasıl etkiler?
*How does using `top_k=1` affect performance and quality?*

- A) Hem daha hızlı hem daha kaliteli / Both faster and better quality
- B) Daha hızlı ama potansiyel olarak daha düşük kalite — tek chunk yetmeyebilir / Faster but potentially lower quality — one chunk may not be enough
- C) Daha yavaş ve daha düşük kalite / Slower and lower quality
- D) Kalite değişmez, sadece daha az bellek kullanır / Quality unchanged, just less memory

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended

**6.** Bir RAG sistemi için test seti tasarla. En az 3 farklı test kategorisini ve her birinden 1 örnek soru yaz.
*Design a test suite for a RAG system. Write at least 3 different test categories and 1 example question each.*

---

**7.** RAG pipeline'ında cevap kalitesi düşükse, sorunu bulmak için hangi adımları takip edersin? Sırayla açıkla.
*If answer quality is poor in your RAG pipeline, what steps do you follow to diagnose the problem? Explain in order.*
