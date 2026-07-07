# Proje Raporu / Project Report

**Proje Adı / Project Name:** Local RAG AI Assistant  
**Tarih / Date:** _______________  
**Öğrenci / Student:** _______________  

---

## 1. Özet / Abstract

*(1 paragraf, maksimum 150 kelime. Bu projenin ne yaptığını, hangi teknolojiyi kullandığını ve ulaşılan sonucu özetle.)*
*(1 paragraph, max 150 words. Summarize what this project does, which technology it uses, and the result achieved.)*

> [Buraya yaz / Write here]

---

## 2. Giriş / Introduction

### 2.1 Problem Tanımı / Problem Statement

*(Hangi sorunu çözdüğünü yaz. LLM'lerin hallucination problemi, offline çalışma ihtiyacı vb.)*
*(Describe the problem you solved. LLM hallucination, need for offline operation, etc.)*

> [Buraya yaz / Write here]

### 2.2 Neden RAG? / Why RAG?

*(RAG'ı neden seçtiğini açıkla — fine-tuning veya prompt stuffing yerine neden RAG?)*
*(Explain why you chose RAG over alternatives like fine-tuning or prompt stuffing.)*

> [Buraya yaz / Write here]

---

## 3. Mimari / Architecture

### 3.1 Bileşenler / Components

| Bileşen | Teknoloji | Görev |
|---|---|---|
| LLM | phi-3.5-mini (Foundry Local) | Cevap üretimi |
| Embedding | qwen3-embedding-0.6b | Metin → vektör |
| Veritabanı | SQLite | Chunk + vektör depolama |
| Arayüz | Streamlit | Web UI |

### 3.2 Pipeline Diyagramı / Pipeline Diagram

```
[Ingest Phase]
docs/*.txt
    |
    v chunking
Paragraphs/Chunks
    |
    v embedding
Float Vectors
    |
    v storage
SQLite (chunks table)

[Query Phase]
User Question
    |
    v embedding
Query Vector
    |
    v cosine similarity
Top-K Chunks
    |
    v augmentation
System Prompt + Context
    |
    v generation (phi-3.5-mini)
Answer + Source Citation
```

---

## 4. Uygulama / Implementation

### 4.1 Kullanılan Teknolojiler / Technologies Used

- **Python 3.11** — ana programlama dili
- **Microsoft Foundry Local SDK** — yerel LLM inference
- **SQLite3** — vektör ve metin depolama
- **Streamlit** — web arayüzü
- **NumPy** — vektör işlemleri

### 4.2 Önemli Kararlar / Key Decisions

*(Hangi tasarım kararlarını aldın ve neden?)*
*(What design decisions did you make and why?)*

**Chunking Stratejisi:**
> [Seçim: paragraf / boyut / cümle — neden? / Choice: paragraph / size / sentence — why?]

**top_k Değeri:**
> [Kaç chunk seçtin ve neden? / How many chunks did you select and why?]

**Embedding Depolama:**
> [JSON string olarak TEXT alanında — SQLite FLOAT[] desteklemediği için / As JSON string in TEXT field — SQLite has no FLOAT[] type]

---

## 5. Test & Sonuçlar / Test & Results

### 5.1 Fonksiyonel Test

| Test Kategorisi | Toplam | Geçti | Başarı % |
|---|---|---|---|
| Cevaplanabilir / Answerable | 5 | ___ | ___% |
| Cevaplanamaz / Unanswerable | 3 | ___ | ___% |
| **Toplam / Total** | 8 | ___ | ___% |

### 5.2 Performans

| Metrik | Değer |
|---|---|
| Ortalama yanıt süresi / Avg response time | ___ s |
| En hızlı / Fastest | ___ s |
| En yavaş / Slowest | ___ s |
| Embedding payı / Embedding share | ___% |
| Generation payı / Generation share | ___% |

### 5.3 Örnek Etkileşimler / Sample Interactions

**Soru 1 (Cevaplanabilir / Answerable):**
> Soru: [yaz / write]  
> Cevap özeti: [yaz / write]  
> Kaynak: [yaz / write]

**Soru 2 (Cevaplanamaz / Unanswerable):**
> Soru: [yaz / write]  
> Cevap: [modelin red cevabı / model's refusal]

---

## 6. Sınırlılıklar / Limitations

*(Ne işe yaramaz? Hangi senaryolarda başarısız olur?)*
*(What doesn't work? In which scenarios does it fail?)*

1. **Dil sınırı:** Sadece İngilizce belgeler destekleniyor / Only English documents supported
2. **Ölçek:** 19 chunk — büyük koleksiyonlar için tam tarama yavaş / Full scan is slow for large collections
3. **Gerçek zamanlı bilgi yok:** Statik bilgi tabanı, güncel olayları bilmiyor / Static knowledge base, no current events
4. [Kendi bulduğun ek sınırlılık / Your own additional limitation]

---

## 7. Öğrenilenler & Sonuç / Lessons Learned & Conclusion

### 7.1 Teknik Öğrenilenler / Technical Learnings

*(Bu projede öğrendiğin en önemli 3 teknik şey)*
*(3 most important technical things you learned in this project)*

1. [Öğrenilenler / Learning]
2. [Öğrenilenler / Learning]
3. [Öğrenilenler / Learning]

### 7.2 Şaşırtan Şeyler / Surprises

*(En çok ne seni şaşırttı?)*
*(What surprised you the most?)*

> [Buraya yaz / Write here]

### 7.3 Gelecek Çalışma / Future Work

*(Bu projeyi geliştirmek için yapılabilecekler)*
*(What could be done to improve this project)*

- [ ] FAISS vector indexing ile büyük ölçek desteği
- [ ] Çok dilli belge desteği
- [ ] [Kendi öneriniz / Your own suggestion]

---

## 8. Kaynaklar / References

1. Microsoft. "Building Your First Local RAG Application with Foundry Local." Microsoft Tech Community Blog, 2024.
2. Microsoft. "Foundry Local Documentation." Microsoft Learn, 2024.
3. Lewis, P. et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." NeurIPS, 2020.
4. SQLite Consortium. "SQLite Documentation." sqlite.org, 2024.
