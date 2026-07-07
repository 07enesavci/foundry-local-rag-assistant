# Hafta 3 Quiz / Week 3 Quiz — Ingest & Retrieval Pipeline

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice

**1.** Belge parçalamanın (chunking) temel amacı nedir?  
*What is the primary purpose of document chunking?*

- A) SQLite dosya boyutunu küçültmek
- B) LLM context window sınırını aşmamak ve daha hassas retrieval sağlamak
- C) Embedding hesaplamasını hızlandırmak
- D) Dosya okuma süresini kısaltmak

---

**2.** SQLite'da embedding vektörü hangi formatta saklanır?  
*In what format is an embedding vector stored in SQLite?*

- A) BLOB binary alanında
- B) Ayrı INTEGER sütunlarda (her boyut için bir sütun)
- C) TEXT alanında JSON dizisi olarak (json.dumps)
- D) SQLite vektör saklayamaz

---

**3.** Retrieval'da cosine similarity kullanılmasının nedeni?  
*Why is cosine similarity used in retrieval?*

- A) Hesaplaması en hızlı yöntemdir
- B) Vektör yönü = anlam benzerliği; uzunluktan bağımsız ölçer
- C) SQLite'ın desteklediği tek formüldür
- D) Her zaman 0.0 ile 1.0 arasında sonuç verir

---

**4.** Ingest pipeline'ın doğru sırası hangisidir?  
*What is the correct order of the ingest pipeline?*

- A) Embed → Chunk → Store
- B) Store → Chunk → Embed
- C) Chunk → Embed → Store
- D) Store → Embed → Chunk

---

**5.** `find_top_chunks(query_vec, db, top_k=3)` ne döndürür?  
*What does `find_top_chunks(query_vec, db, top_k=3)` return?*

- A) Tüm chunk'ların listesi
- B) Yalnızca en yüksek skorlu tek chunk
- C) Cosine skoruna göre azalan sıralı ilk 3 chunk
- D) Embedding vektörlerinin ortalaması

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended

**6.** Overlap neden kullanılır? 50 karakterlik overlap ne anlama gelir ve ne tür içerik kaybını önler?  
*Why is overlap used? What does 50-char overlap mean and what type of content loss does it prevent?*

---

**7.** Milyonlarca chunk içeren büyük bir belge koleksiyonunda tüm DB'yi taramak neden verimsizdir? Bu problemi çözen iki alternatif yöntemi adlandır.  
*Why is full DB scan inefficient for a large collection with millions of chunks? Name two alternative methods that solve this problem.*
