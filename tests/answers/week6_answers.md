# Hafta 6 Cevap Anahtarı / Week 6 Answer Key

## Bölüm A / Section A

| Soru | Cevap | Açıklama |
|------|-------|----------|
| 1 | **C** | Kurulum talimatları olmadan kimse projeyi çalıştıramaz. README'nin birincil amacı budur. |
| 2 | **B** | İyi isimlendirilmiş fonksiyonlar WHAT'ı zaten anlatır. WHY ise gizli kısıtları (neden json.dumps, neden top_k=3) açıklar — bunlar koddan okunamaz. |
| 3 | **C** | Sınırlılıkları açıklamak, kullanıcıların sistemi yanlış kullanmasını önler ve mühendislik dürüstlüğünü gösterir. |
| 4 | **B** | Canlı demo izleyicinin sistemi anlamasını sağlar. Teori anlatmak yerine göstermek çok daha etkilidir. |
| 5 | **C** | "I don't know" demek, uydurulmuş bir cevap vermekten çok daha güvenilir bir AI davranışıdır. Bu RAG'ın temel vaadini kanıtlar. |

## Bölüm B / Section B

**6. Proje Raporu Bölümleri (7 puan)**

| Bölüm | Açıklama | Puan |
|---|---|---|
| **Özet** | Projenin tek paragrafta özeti | 1p |
| **Giriş** | Problem tanımı + RAG neden seçildi | 1p |
| **Yöntem / Mimari** | Pipeline diyagramı + 5 adım açıklaması | 1p |
| **Uygulama** | Kullanılan teknolojiler, önemli kod kararları | 1p |
| **Test & Sonuçlar** | Fonksiyonel test %, ortalama yanıt süresi | 1p |
| **Sınırlılıklar** | Ne işe yaramaz, neden, gelecekte nasıl çözülür | 1p |
| **Sonuç** | Öğrenilenler + gelecek çalışma önerileri | 1p |

---

**7. Kişisel Deneyim (Açık Uçlu / Open-Ended)**

Bu sorunun tek doğru cevabı yoktur. Değerlendirme kriterleri:

- Özgün bir gözlem paylaşıldı mı? (1p)
- Somut bir iyileştirme önerildi mi? (1p)
- Dürüst yazıldı mı? (1p)

**Örnek iyi cevap:**
"En çok şaşırdığım şey encoding sorunları oldu — Windows'ta Türkçe karakterler script'i çökertiyordu. Bir sonraki versiyonda baştan UTF-8 zorunluluğunu CLAUDE.md'ye yazardım. Ayrıca FAISS ile vektör indexleme eklemek isterdim."
