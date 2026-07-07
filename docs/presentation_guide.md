# Final Presentation Guide / Final Sunum Rehberi

## Genel Bakış / Overview

**Süre / Duration:** 5 dakika sunum + 2 dakika soru-cevap  
**Format:** Canlı demo + kısa slayt  
**Hedef kitle / Audience:** Bilgisayar bilimi öğrencileri + eğitmenler  

---

## 5 Dakikalık Sunum Taslağı / 5-Minute Script

### 00:00 — Giriş / Introduction (30 saniye)

> "Merhaba! Ben [İsim]. Projem: Microsoft Foundry Local kullanarak tamamen çevrimdışı çalışan bir Soru-Cevap asistanı. İnternet yok, bulut yok — tüm AI işlemleri kendi laptopumda."

> "Hello! I'm [Name]. My project: a fully offline Q&A assistant using Microsoft Foundry Local. No internet, no cloud — all AI runs on my own laptop."

---

### 00:30 — Problem / Problem Statement (45 saniye)

> "Büyük dil modelleri hallucinate eder — bilmedikleri konularda yanlış bilgi üretirler. RAG bunu çözer: modele cevap üretmeden önce gerçek belgelerden alınan bağlamı veririz."

> "Large language models hallucinate — they make up answers when they don't know. RAG solves this: we give the model real document context before it generates an answer."

**[SLAYT: Hallucination örneği vs RAG cevabı]**

---

### 01:15 — Mimari / Architecture (60 saniye)

> "Pipeline şöyle çalışır: [diagram göster]
> 1. Chunk: belgeler küçük parçalara bölünür
> 2. Embed: her parça sayısal vektöre dönüştürülür  
> 3. Store: SQLite veritabanına kaydedilir
> 4. Retrieve: soru vektörü ile en benzer parçalar bulunur
> 5. Generate: LLM bu parçaları bağlam olarak kullanarak cevap üretir"

**[SLAYT: 5 adımlı pipeline diyagramı]**

---

### 02:15 — Canlı Demo / Live Demo (120 saniye)

**Demo Senaryosu 1 — Cevaplanabilir:**
```
Soru: "What is RAG and why is it useful?"
→ Beklenti: kaynak gösterimli, doğru cevap
→ Vurgu: "According to rag_technique.txt..."
```

**Demo Senaryosu 2 — Cevaplanamaz:**
```
Soru: "What is the weather in Istanbul today?"
→ Beklenti: "I don't have that information..."
→ Vurgu: Uydurmuyor! Güvenilir AI davranışı.
```

> "Dikkat edin — model bilmediği soruyu uydurmak yerine reddediyor. Bu RAG'ın temel vaadi."

---

### 04:15 — Sonuçlar / Results (30 saniye)

> "Test sonuçları: 8 soruda [X]% başarı. Ortalama yanıt süresi [X] saniye. Tamamen çevrimdışı, sıfır internet."

**[SLAYT: Test tablosu + performans rakamları]**

---

### 04:45 — Öğrenilenler / Lessons Learned (15 saniye)

> "En öğretici şey [burada en çok şaşırdığın şeyi söyle]. Bir sonraki versiyonda [iyileştirme önerisi] eklemek istiyorum."

---

## Demo Hazırlık Kontrol Listesi / Demo Prep Checklist

Sunum öncesi **mutlaka** yapılacaklar:

- [ ] `python exercises/week4/02_rag_pipeline.py` — DB oluşturuldu
- [ ] `streamlit run app.py` — uygulama açık, çalışıyor
- [ ] 2 test sorusu not alındı (answerable + unanswerable)
- [ ] Demo soruları tek kez çalıştırıldı — beklenen cevaplar geldi
- [ ] Streamlit sayfasının URL'si hazır: `http://localhost:8501`
- [ ] Laptop şarjda / internet bağlantısı gerekmiyor (offline!)

---

## Slayt İçeriği Önerisi / Slide Content Suggestion

**Slayt 1 — Başlık:** Proje adı, öğrenci adı, tarih

**Slayt 2 — Problem:** 
- LLM hallucinates → RAG çözüm

**Slayt 3 — Pipeline:**
```
docs/*.txt → Chunk → Embed → SQLite
Question → Embed → Retrieve → Generate → Answer
```

**Slayt 4 — Teknolojiler:**
- Foundry Local (phi-3.5-mini, qwen3-embedding-0.6b)
- SQLite, Python, Streamlit

**Slayt 5 — Sonuçlar:**
- Test başarısı: ___% 
- Ortalama hız: ___ s

**Slayt 6 — Öğrenilenler + Gelecek:**
- 3 ana öğrenilenler
- 1 gelecek iyileştirme

---

## Soru-Cevap Hazırlığı / Q&A Preparation

Beklenen sorular ve kısa cevaplar:

| Soru | Kısa Cevap |
|---|---|
| "Neden SQLite, neden PostgreSQL değil?" | SQLite sunucu gerektirmez, tek dosya, Python'a dahil — küçük proje için ideal. |
| "top_k kaç?" | 3. Daha fazla bağlam = daha iyi cevap ama daha yavaş. Trade-off. |
| "Türkçe belgelerle çalışır mı?" | Evet ama embedding modeli İngilizceye daha iyi optimize. |
| "GPU gerekiyor mu?" | Hayır! Foundry Local CPU ile çalışıyor. |
| "Fine-tuning neden yapmadın?" | Fine-tuning çok daha pahalı ve zaman alır. RAG aynı hedefe daha ucuza ulaşır. |
| "Büyük belge koleksiyonu için ne yaparsın?" | FAISS veya özel vector DB (Qdrant, Chroma) kullanılır. |
