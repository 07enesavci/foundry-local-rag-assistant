# Hafta 1 Quiz — Cevap Anahtarı / Answer Key

## Bölüm A: Çoktan Seçmeli / Multiple Choice

**1. Doğru cevap / Correct answer: b) Retrieval-Augmented Generation**

RAG = Retrieve (Getir) + Augment (Zenginleştir) + Generate (Üret).
Bu 3 adım LLM'in kendi bilgisi yerine gerçek belgelerden cevap üretmesini sağlar.

---

**2. Doğru cevap / Correct answer: c) İnternet bağlantısı gerektirmez (çıkarım için)**

Foundry Local modelleri yerel cihazda çalıştırır. Model bir kez indirildikten sonra
çıkarım (inference) için internet gerekmez. İlk indirme için internet gereklidir.

---

**3. Doğru cevap / Correct answer: c) Retrieve → Augment → Generate**

Önce ilgili belgeler GETİRİLİR (vector search).
Sonra bu belgeler soruyla birleştirilerek prompt ZENGİNLEŞTİRİLİR.
En son LLM bu prompt'u kullanarak cevap ÜRETİR.

---

**4. Doğru cevap / Correct answer: b) Dosya doğrudan çalıştırıldığında**

`python dosya.py` ile çalıştırıldığında `__name__ = "__main__"` olur → if bloğu çalışır.
`import dosya` ile import edildiğinde `__name__ = "dosya"` olur → if bloğu çalışmaz.

---

**5. Doğru cevap / Correct answer: c) Gerekli paketleri listeler**

`pip install -r requirements.txt` komutu bu dosyayı okuyarak tüm bağımlılıkları kurar.
Bu sayede proje başka bir bilgisayarda kolayca kurulabilir.

---

## Bölüm B: Açık Uçlu / Open-Ended

**6. (2 puan)**

RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan bağlam sağlar.
LLM kendi eğitim verisine değil, verilen belgelere dayanarak cevap üretir.
Bu "hallucination"ı azaltır çünkü model uydurma yerine var olan metni kullanır.
Ayrıca cevabın hangi kaynaktan geldiği gösterilebilir.

_Puanlama: 1 puan = bağlam sağlandığını söyledi, 1 puan = hallucination bağlantısını kurdu_

---

**7. (2 puan)**

Avantaj örnekleri:
- İnternet bağlantısı gerektirmez (çıkarım için)
- Veri gizliliği sağlar (veri buluta gitmiyor)
- Ücretsizdir
- CPU'da çalışır, GPU zorunlu değil

Dezavantaj örnekleri:
- İlk kurulumda model indirmesi gerekir (~3GB disk)
- GPT-4 gibi büyük bulut modellerine kıyasla yavaş
- Model çeşidi sınırlı

_Puanlama: 1 puan avantaj + 1 puan dezavantaj_

---

**8. (2 puan)**

`src/` klasörü sorumlulukları ayırır:
- Her dosya tek bir iş yapar (tek sorumluluk ilkesi)
- Kod okunabilir ve test edilebilir olur
- Modüller bağımsız geliştirilebilir ve değiştirilebilir
- Büyük projelerde dosya aramak kolaylaşır

_Puanlama: 1 puan = tek sorumluluk, 1 puan = okunabilirlik/test edilebilirlik_

---

**9. (2 puan)**

Evet, hata var. `greet(123)` → `TypeError: can only concatenate str (not "int") to str`

Düzeltme seçenekleri:
```python
greet(str(123))      # 123'ü string'e çevir
greet("123")         # Direkt string ver
greet("Emirhan")     # Anlamlı bir isim ver
```

Açıklama: Python'da `+` operatörü ile string ve int birleştirilemez.
`str()` fonksiyonu ile dönüşüm gerekir.

_Puanlama: 1 puan = hatayı tespit etti, 1 puan = doğru düzeltme + açıklama_

---

**10. (2 puan)**

RAG, LLM'e cevap üretmeden önce gerçek belgelerden bağlam sağlar.
LLM bu bağlamı kullanarak cevap üretir — eğitim verisindeki yanlış bilgilere değil,
verilen gerçek belgelere dayanır. Böylece model "uyduramaz" çünkü cevabı belgede
görmesi gerekir. Bilmiyorsa "bilmiyorum" demesi için talimat da verilebilir.

_Puanlama: 1 puan = bağlamın rolü, 1 puan = neden hallucination azalır_
