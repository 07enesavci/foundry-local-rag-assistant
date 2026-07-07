# Hafta 6: Documentation & Final Presentation / Week 6: Dokümantasyon & Final Sunum

> **TR:** Bu bölümde proje raporunu yazıyor, kodu temizliyor ve sunumu hazırlıyoruz.
> **EN:** In this section we write the project report, clean up the code, and prepare the presentation.

---

## 1. Proje Raporu / Project Report

### Rapor Yapısı / Report Structure

İyi bir proje raporu şu bölümleri içerir:

```
1. Özet / Abstract         (1 paragraf / 1 paragraph)
2. Giriş / Introduction    (problem + motivasyon)
3. Yöntem / Method         (RAG pipeline mimarisi)
4. Uygulama / Implementation (teknik detaylar)
5. Test & Sonuçlar / Results (fonksiyonel + performans)
6. Tartışma / Discussion   (sınırlılıklar, öğrenilenler)
7. Sonuç / Conclusion      (özet + gelecek çalışma)
8. Kaynaklar / References
```

Şablonu kullan: `docs/project_report_template.md`

### Teknik Yazım İpuçları / Technical Writing Tips

- **Kısa ve net** — her cümle bir fikir taşır
- **Aktif ses** — "Pipeline processes documents" değil "Documents are processed by pipeline"
- **Somut rakamlar** — "Fast" değil "Average response: 4.2s"
- **Şekil/Tablo** — görsel öğeler çok bilgi aktarır

---

## 2. Kod Temizliği / Code Cleanup

### Kontrol Listesi

```python
# KALDIR / REMOVE:
print("DEBUG:", something)    # debug print'ler
import os  # kullanılmayan import

# EKLE / ADD (sadece WHY belirli değilse):
# Embedding stored as JSON string — SQLite has no FLOAT[] type

# ADLANDIR / RENAME (açıklayıcı isim):
x = ...           # kötü
query_embedding = ...  # iyi
```

### PEP 8 Temel Kurallar

- Fonksiyonlar: `snake_case`
- Sınıflar: `PascalCase`
- Sabitler: `UPPER_CASE`
- Maksimum satır uzunluğu: 79 karakter

---

## 3. README.md

Bir README şunları içermelidir:

```markdown
# Local RAG AI Assistant

Kısa açıklama — ne yapar, neden özel.

## Gereksinimler / Requirements
- Python 3.11+
- Microsoft Foundry Local

## Kurulum / Setup
pip install -r requirements.txt

## Çalıştırma / Run
streamlit run app.py

## Mimari / Architecture
[kısa açıklama + diagram]

## Bilinen Sınırlılıklar / Known Limitations
- Only works with documents in the docs/ folder
- Requires ~4GB RAM for both models
```

---

## 4. Final Sunum / Final Presentation

### 5 Dakikalık Sunum Taslağı / 5-Minute Presentation Script

| Bölüm | Süre | İçerik |
|---|---|---|
| Giriş / Intro | 0:30 | Proje adı, tek cümle açıklama |
| Problem | 0:45 | Neden RAG? Hallucination sorunu |
| Mimari | 1:00 | Pipeline diyagramı (5 adım) |
| Demo | 2:00 | 2 soru sor: 1 answerable + 1 unanswerable |
| Sonuçlar | 0:30 | Test sonuçları, performans |
| Öğrenilenler | 0:15 | 1-2 şaşırtıcı bulgu |

### Demo Hazırlığı / Demo Preparation

**Önceden yapılacaklar / Pre-demo checklist:**
- [ ] `python exercises/week4/02_rag_pipeline.py` çalıştırıldı (DB hazır)
- [ ] `streamlit run app.py` açık
- [ ] Test soruları not alındı
- [ ] Cevap veremediği soru hazır (bilinmeyen soru testi)

**Demo soruları / Demo questions:**
```
Answerable: "What is RAG and how does it work?"
→ Beklenti: kaynaklı, doğru cevap

Unanswerable: "What is the weather in Istanbul today?"
→ Beklenti: "I don't have that information"
```

### Sunum İpuçları / Presentation Tips

1. **Terminology** — "Hallucination" gibi teknik terimleri açıkla
2. **Demo önce** — izleyiciyi şaşırt, sonra nasıl çalıştığını anlat
3. **Sorunları paylaş** — "encoding hatası bizi 2 saat uğraştırdı" — bu dürüstlük saygı kazandırır
4. **Kaynak göster** — Microsoft Foundry Local, hangi modeller, hangi tutorial

---

## 5. Referanslar / References

- [Microsoft Foundry Local Docs](https://learn.microsoft.com/foundry-local)
- [Build a RAG Application Tutorial](https://learn.microsoft.com)
- [SQLite Documentation](https://sqlite.org)
- RAG original paper: Lewis et al. 2020 — "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"

---

## Hafta 6 Kontrol Listesi / Week 6 Checklist

- [ ] `01_project_checklist.py` — 100% tamamlandı
- [ ] `docs/project_report_template.md` dolduruldu
- [ ] README.md güncellendi
- [ ] Kod: debug print'ler kaldırıldı, gereksiz import'lar temizlendi
- [ ] Demo: 2 soru hazır (1 answerable, 1 unanswerable)
- [ ] Sunum taslağı hazır (5 dakikalık)
- [ ] Sunumu bir kez prova yaptım

## Hafta 6 Tekrar Soruları / Week 6 Review Questions

1. Bir RAG projesinin "sınırlılıkları" neler olabilir? 3 örnek ver.
2. README'de mutlaka olması gereken 3 bölüm hangisi?
3. Demo sırasında internete bağlantı kesilirse ne olur? Nasıl önlem alırsın?
4. Kodda yorum eklerken WHAT mi yoksa WHY mi yazılır? Neden?
5. Projeyi geliştirmek için yapabileceğin 2 gelecek çalışma ne olabilir?
