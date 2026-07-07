"""
Hafta 3, Egzersiz 1: Belge Parcalama / Week 3, Exercise 1: Document Chunking
=============================================================================
RAG'in ilk adimi: ham metni retrieve edilebilir parcalara (chunk) bolmek.
The first step of RAG: splitting raw text into retrievable chunks.

Foundry gerektirmez / No Foundry needed
Calisma suresi / Runtime: ~2 saniye
"""

# =============================================================================
# ORNEKLER / SAMPLE DOCUMENTS
# Gercek projede bunlar docs/ klasorunden okunur.
# In a real project these are read from the docs/ folder.
# =============================================================================

SAMPLE_DOCS = [
    {
        "source": "python_intro.txt",
        "content": """Python, Guido van Rossum tarafindan 1991 yilinda olusturulan yuksek seviyeli bir programlama dilidir.
Okunabilir sozdizimi ile ogrenmesi kolaydir.

Python'un temel ozellikleri: dinamik tip sistemi, otomatik bellek yonetimi, genis standart kutuphane.
Veri bilimi, web gelistirme, yapay zeka alanlarinda yaygin olarak kullanilir.

Python yorumlamali bir dildir, yani kod satirlari aninda calistirilir.
Bu ozellik, hizli prototipleme ve interaktif gelistirme icin idealdir.

Zen of Python: okunabilirlik onemlidir, basit karmasiktan daha iyidir,
pratiklik puerizmin onunde gelir.""",
    },
    {
        "source": "rag_overview.txt",
        "content": """RAG (Retrieval-Augmented Generation), dil modellerini dis bilgi kaynaklariyla zenginlestiren bir yarim desenidir.
Modelin egitim verisinde olmayan bilgileri kullanmasini saglar.

RAG'in uc adimi vardir:
1. RETRIEVE: Sorguyla alakali belgeler vektorel arama ile bulunur.
2. AUGMENT: Bulunan belgeler prompt'a eklenerek bagiam olusturulur.
3. GENERATE: LLM bu baglami kullanarak dogrulukla cevap uretir.

RAG'in en buyuk avantaji, modelin "hallucination" uretme riskini azaltmasidir.
Model, kendi egitim bilgisinden degil, verilen belgelerden cevap uretir.

RAG uygulamalari genellikle bir vektor veritabani ile calisir.
Belgeler embedding vektorlerine donusturulerek depolanir.""",
    },
]

# =============================================================================
# ADIM 1: PARAGRAF BAZLI PARCALAMA / PARAGRAPH-BASED CHUNKING
# =============================================================================

def chunk_by_paragraphs(text: str) -> list[str]:
    """Metni bos satirlara gore parcala. / Split text by blank lines."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    return paragraphs


# =============================================================================
# ADIM 2: KARAKTER SINIRLI PARCALAMA / CHARACTER-LIMITED CHUNKING
# (Gercek projede kullanilan strateji / Strategy used in the real project)
# =============================================================================

def chunk_by_size(text: str, chunk_size: int = 300, overlap: int = 50) -> list[str]:
    """
    Metni maksimum chunk_size karakterlik parcalara bol.
    Parcalar arasinda overlap kadar ustu liste tekrar eder (context korumak icin).

    Split text into chunks of max chunk_size characters.
    Chunks overlap by 'overlap' characters to preserve context between them.
    """
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = ""

    for para in paragraphs:
        if len(current) + len(para) + 2 <= chunk_size:
            current = (current + "\n\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            # Overlap: bir onceki parcayin sonunu yeni parcaya ekle
            # Overlap: prepend end of previous chunk for context continuity
            if overlap > 0 and current:
                tail = current[-overlap:]
                current = (tail + "\n\n" + para).strip()
            else:
                current = para

    if current:
        chunks.append(current)

    return chunks


# =============================================================================
# ADIM 3: CUMLE BAZLI PARCALAMA / SENTENCE-BASED CHUNKING
# =============================================================================

def chunk_by_sentences(text: str, max_sentences: int = 3) -> list[str]:
    """Her parcada en fazla max_sentences cumle olsun. / Max sentences per chunk."""
    sentences = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        # Nokta, !, ? ile biten cumleler
        for s in line.replace("!", ".").replace("?", ".").split("."):
            s = s.strip()
            if len(s) > 10:
                sentences.append(s)

    chunks = []
    for i in range(0, len(sentences), max_sentences):
        chunk = ". ".join(sentences[i:i + max_sentences])
        if chunk:
            chunks.append(chunk + ".")
    return chunks


# =============================================================================
# KARSILASTIRMA / COMPARISON
# =============================================================================

def compare_strategies(doc: dict) -> None:
    text = doc["content"]
    source = doc["source"]

    print(f"\n{'='*60}")
    print(f"[DOC] {source} ({len(text)} karakter/chars)")
    print(f"{'='*60}")

    strategies = [
        ("Paragraf / Paragraph", chunk_by_paragraphs(text)),
        ("Boyut-300 / Size-300", chunk_by_size(text, 300, 50)),
        ("Cumle-3 / Sentence-3", chunk_by_sentences(text, 3)),
    ]

    for name, chunks in strategies:
        avg = sum(len(c) for c in chunks) / len(chunks) if chunks else 0
        print(f"\n  [{name}]")
        print(f"    Parca sayisi / Chunk count : {len(chunks)}")
        print(f"    Ortalama boyut / Avg size  : {avg:.0f} karakter/chars")
        print(f"    Parca 1 / Chunk 1 preview  : {chunks[0][:80]}..." if chunks else "")


def main():
    print("=" * 60)
    print("HAFTA 3 - EGZERSIZ 1: Belge Parcalama / Document Chunking")
    print("=" * 60)

    for doc in SAMPLE_DOCS:
        compare_strategies(doc)

    print("\n" + "=" * 60)
    print("KARSILASTIRMA SONUCLARI / COMPARISON RESULTS")
    print("=" * 60)
    print("""
  Strateji     | Avantaj              | Dezavantaj
  -------------|----------------------|-------------------
  Paragraf     | Anlam butunlugu      | Farkli uzunluklar
  Boyut (300c) | Tutarli boyut        | Cumle kesilebilir
  Cumle (3)    | Dilbilgisel netlik   | Baglam kaybi

  Gercek projemiz (src/ingest.py) PARAGRAF + BOYUT stratejisini
  birlestirir: once paragraflara boler, 400 karakter limitini asinca
  yeni parca baslatir.

  Our real project (src/ingest.py) combines PARAGRAPH + SIZE:
  splits by paragraphs first, starts a new chunk if limit exceeded.
""")

    # -----------------------------------------------------------------
    # GOREV / TASK
    # -----------------------------------------------------------------
    print("GOREV / TASK " + "=" * 46)
    print("""
  1. DENE: chunk_by_size(text, chunk_size=200) cagir ve 300 ile karsilastir.
     TRY: Call chunk_by_size(text, 200) and compare with 300.

  2. DENE: chunk_by_paragraphs yerine chunk_by_sentences kullan.
     TRY: Use chunk_by_sentences instead of chunk_by_paragraphs.

  3. YAZ: Kendi chunk_by_words(text, max_words=50) fonksiyonunu yaz.
     WRITE: Your own chunk_by_words(text, max_words=50) function.

  Referans: src/ingest.py  -> split_into_chunks()
  Sonraki egzersiz / Next: 02_embed_and_store.py
""")


if __name__ == "__main__":
    main()
