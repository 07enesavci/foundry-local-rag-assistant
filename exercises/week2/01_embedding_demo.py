"""
HAFTA 2 - EGZERSIZ 1: Embedding Nedir?
WEEK 2  - EXERCISE 1: What are Embeddings?

TR: Metni sayisal vektore donustur ve benzerligi gorsel olarak karsilastir.
EN: Convert text to numeric vectors and visually compare similarity.
"""

import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from foundry_local_sdk import FoundryLocalManager, Configuration

MODEL = "qwen3-embedding-0.6b"

# ── Test cumleler / Test sentences ─────────────────────────────────────────
SENTENCES = [
    "Python is a programming language",        # 0
    "Python is used for data science",          # 1 -- 0'a benzer / similar to 0
    "I love eating pizza",                      # 2 -- farkli / different
    "Machine learning uses algorithms",         # 3
    "Deep learning is a subset of ML",          # 4 -- 3'e benzer / similar to 3
]


def get_embedding_client():
    if FoundryLocalManager.instance is None:
        config = Configuration(app_name="foundry-rag")
        FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(MODEL)
    model.download()
    model.load()
    return model.get_embedding_client()


def cosine_similarity(a: list, b: list) -> float:
    import math
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(x ** 2 for x in b))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def print_similarity_matrix(sentences: list, embeddings: list):
    """
    TR: Tum cumle ciftleri arasindaki benzerligi tablo olarak yazdir.
    EN: Print similarity between all sentence pairs as a table.
    """
    n = len(sentences)
    print("\n[BENZERLIK MATRISI / SIMILARITY MATRIX] (0=farkli, 1=ayni)")
    print()

    # Baslik satiri / Header row
    header = "         " + "".join(f"  [{i}]  " for i in range(n))
    print(header)
    print("-" * len(header))

    for i in range(n):
        row = f"  [{i}]    "
        for j in range(n):
            sim = cosine_similarity(embeddings[i], embeddings[j])
            bar = "####" if sim > 0.9 else "++++" if sim > 0.7 else "...." if sim > 0.4 else "    "
            row += f" {bar} "
        print(row)

    print()
    print("  #### = cok benzer/very similar (>0.9)")
    print("  ++++ = benzer/similar (>0.7)")
    print("  .... = biraz benzer/somewhat similar (>0.4)")
    print("       = farkli/different")


def find_most_similar_pair(sentences: list, embeddings: list):
    best_score, best_pair = -1, (0, 1)
    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            score = cosine_similarity(embeddings[i], embeddings[j])
            if score > best_score:
                best_score, best_pair = score, (i, j)
    return best_pair, best_score


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 -- Embedding Demo")
    print("=" * 60)

    print("\n[1/3] Embedding modeli yukleniyor / Loading embedding model...")
    client = get_embedding_client()
    print("      OK Hazir / Ready")

    print("\n[2/3] Cumleler embed ediliyor / Embedding sentences...")
    embeddings = []
    for i, sentence in enumerate(SENTENCES):
        resp = client.generate_embedding(sentence)
        vec = resp.data[0].embedding
        embeddings.append(vec)
        print(f"      [{i}] {sentence[:45]:<45} -> {len(vec)} boyutlu / {len(vec)}-dim vector")

    print("\n[3/3] Sonuclar / Results:")
    print_similarity_matrix(SENTENCES, embeddings)

    pair, score = find_most_similar_pair(SENTENCES, embeddings)
    print(f"\n[EN BENZER CIFT / MOST SIMILAR PAIR]:")
    print(f"   [{pair[0]}] {SENTENCES[pair[0]]}")
    print(f"   [{pair[1]}] {SENTENCES[pair[1]]}")
    print(f"   Benzerlik / Similarity: {score:.4f}")

    print("\nOK Embedding demo tamamlandi / Embedding demo complete!")

    # ── GOREV / TASK ──────────────────────────────────────────────────────────
    # TR: SENTENCES listesine Turkce cumleler ekle.
    #     Turkce-Ingilizce ayni anlama gelen cumleler benzer mi?
    # EN: Add Turkish sentences to the SENTENCES list.
    #     Are Turkish-English sentences with same meaning similar?
