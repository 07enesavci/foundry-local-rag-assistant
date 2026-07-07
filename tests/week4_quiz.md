# Hafta 4 Quiz / Week 4 Quiz — LLM Integration & RAG Pipeline

## Bölüm A: Çoktan Seçmeli / Section A: Multiple Choice

**1.** Chat modeli ile embedding modeli arasındaki temel fark nedir?  
*What is the key difference between a chat model and an embedding model?*

- A) İkisi de aynı görevi yapar, sadece boyutları farklı
- B) Chat metin üretir, embedding vektör üretir
- C) Embedding modeli her zaman daha büyüktür
- D) Chat modeli GPU gerektirir, embedding gerektirmez

---

**2.** RAG pipeline'ında "Augment" adımı tam olarak ne yapar?  
*What exactly does the "Augment" step do in the RAG pipeline?*

- A) Modeli yeniden eğitir
- B) Embedding vektörlerini günceller
- C) Retrieved chunk'ları sistem promptuna ekleyerek LLM'e zenginleştirilmiş prompt oluşturur
- D) SQLite'ı sorgular ve yeni kayıt ekler

---

**3.** RAG'da kaynak gösterimi (source citation) nasıl sağlanır?  
*How is source citation achieved in RAG?*

- A) Model bunu otomatik olarak yapar, özel bir şey gerekmez
- B) System prompt'a "kaynak belirt" talimatı eklenir; context'te kaynak adı verilir
- C) SQLite trigger'ları ile otomatik eklenir
- D) Embedding modeli kaynak bilgisini vektöre gömer

---

**4.** "Bilinmeyen soru" testi neden önemlidir?  
*Why is the "unknown question" test important?*

- A) Modelin hızını ölçmek için
- B) Context dışına çıkıldığında modelin hallucinate etmediğini doğrulamak için
- C) SQLite indexini optimize etmek için
- D) Embedding modelini kalibre etmek için

---

**5.** `chat_client.complete_chat()` fonksiyonuna hangi format gönderilir?  
*What format is sent to `chat_client.complete_chat()`?*

- A) Tek bir string
- B) `role` ve `content` anahtarlarına sahip dict listesi
- C) Pandas DataFrame
- D) JSON dosya yolu

---

## Bölüm B: Açık Uçlu / Section B: Open-Ended

**6.** RAG pipeline'ının 5 adımını sırasıyla yaz ve her birinin görevini tek cümleyle açıkla.  
*Write the 5 RAG pipeline steps in order and explain each one's role in one sentence.*

---

**7.** CLI chatbot ile Streamlit chatbot arasındaki farkları karşılaştır. Her birinin en az bir avantajını ve bir dezavantajını yaz.  
*Compare the CLI chatbot vs the Streamlit chatbot. Write at least one advantage and one disadvantage for each.*
