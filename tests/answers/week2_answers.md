# Hafta 2 Quiz — Cevap Anahtarı / Answer Key

## Bölüm A: Çoktan Seçmeli / Multiple Choice

**1. Doğru cevap / Correct answer: b) -1 ile 1**

Cosine, iki vektör arasındaki açının trigonometrik fonksiyonudur.
cos(0°) = 1 (aynı yön), cos(90°) = 0 (dik açı), cos(180°) = -1 (zıt yön).
Bu nedenle aralık her zaman [-1, 1] içinde kalır.

---

**2. Doğru cevap / Correct answer: c) Vektörler tamamen aynı yönde**

cos(θ) = 1 → θ = 0° → vektörler paralel, aynı yönde.
Bu, iki metnin anlamlarının neredeyse identik olduğunu gösterir.
1.0 değeri gerçekte nadiren görülür; 0.95+ zaten çok benzer kabul edilir.

---

**3. Doğru cevap / Correct answer: b) Ayrı sunucu gerektirmez**

SQLite tek bir `.db` dosyasında çalışır.
Python'un standart kütüphanesinde `sqlite3` modülü dahildir — kurulum gerekmez.
`sqlite3.connect("dosya.db")` ile anında bağlanılabilir.

---

**4. Doğru cevap / Correct answer: b) Metin ve sorguları vektöre dönüştürmek**

Embedding modeli RAG'da iki yerde kullanılır:
1. İngest aşamasında: her belge chunk'ı vektöre çevrilir ve DB'ye kaydedilir
2. Sorguda: kullanıcının sorusu vektöre çevrilir, DB'deki vektörlerle karşılaştırılır

Cevap üreten model ise chat modelidir (phi-3.5-mini).

---

**5. Doğru cevap / Correct answer: c) Modelin davranışını ve rolünü belirler**

System prompt modele şunları söyler:
- Rolü nedir ("Sen bir yardımcı AI'sın")
- Nasıl davranmalı ("Sadece bağlamı kullan")
- Ne yapmamalı ("Bilmiyorsan uydurmadan söyle")

User prompt ise kullanıcının gerçek sorusunu içerir.

---

## Bölüm B: Açık Uçlu / Open-Ended

**6. (3 puan)**

Formül:
```
            A · B
cos(θ) = -----------
           |A| × |B|
```

**A · B (nokta çarpım / dot product):**
Her pozisyondaki elemanları çarp ve topla: Σ(aᵢ × bᵢ)
Örnek: A=[1,0], B=[1,0] → (1×1)+(0×0) = 1

**|A| (büyüklük / magnitude):**
Her elemanın karesini al, topla, karekök çek: √(Σaᵢ²)
Örnek: |[3,4]| = √(9+16) = √25 = 5

**Sonucun yorumu:**
1.0 = tamamen aynı, 0 = dik açı (ilgisiz), -1 = zıt anlam

_Puanlama: 1 puan formül, 1 puan A·B açıklaması, 1 puan |A| açıklaması_

---

**7. (2 puan)**

`LIKE '%keyword%'` sadece tam kelime eşleştirmesi yapar.
"araba" ve "otomobil" eşleşmez.
"Python programming" sorgusu "coding in Python" içeriğiyle eşleşmez.

Embedding ise anlamsal benzerliği ölçer.
Farklı kelimelerle yazılmış aynı anlam bulunabilir.
"car" sorgusu "automobile" içeriğiyle yüksek benzerlik gösterir.

_Puanlama: 1 puan LIKE'ın sınırı, 1 puan embedding'in anlamsal avantajı_

---

**8. (2 puan)**

Bu sorgu:
1. `documents` tablosundan `content` sütununu seçer
2. Yalnızca `source = 'rag_explained.txt'` olan satırları getirir
3. `chunk_idx` sırasına göre sıralar (1, 2, 3... şeklinde)

Sonuç: `rag_explained.txt` belgesinin tüm parçaları, orijinal sırasıyla döner.

_Puanlama: 1 puan filtreleme, 1 puan sıralama amacı_

---

**9. (1 puan)**

İyileştirme — System prompt ve daha spesifik soru:
```python
messages = [
    {
        "role": "system",
        "content": "You are a concise AI expert. Answer in 2-3 sentences."
    },
    {
        "role": "user",
        "content": "What is AI and give one real-world example?"
    }
]
```

Neden daha iyi: System prompt kısıtlama koyar, user prompt spesifik + örnek ister.

_Puanlama: 1 puan — system prompt eklendi ve/veya soru spesifik hale getirildi_

---

**10. (2 puan)**

3 boyutlu vektör sadece 3 özelliği temsil edebilir (örneğin: konu, duygu, tür).
Dil çok boyutludur: zaman, yer, niyet, nüans, bağlam, kültürel anlam...
512 veya 1536 boyut, modelin bu nüansları ayrı ayrı yakalayabilmesini sağlar.

Analoji: 3 piksel ile bir yüzü tanıyamazsın. Milyonlarca piksel gerekir.
Embedding'de "piksel" = boyut (dimension).

_Puanlama: 1 puan = az boyutun yetersizliği, 1 puan = çok boyutun ne temsil ettiği_
