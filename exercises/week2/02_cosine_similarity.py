"""
HAFTA 2 - EGZERSIZ 2: Cosine Similarity Sifirdan
WEEK 2  - EXERCISE 2: Cosine Similarity From Scratch

TR: Formulu adim adim uygula, sonra numpy ile karsilastir.
EN: Apply the formula step by step, then verify with numpy.
"""

import math
import sys

import numpy as np

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


# ──────────────────────────────────────────────────────────────────────────────
#  FORMUL / FORMULA:
#
#              A * B
#  cos(t) = -----------
#             |A| x |B|
#
#  A * B  = nokta carpim   / dot product   = sum(ai * bi)
#  |A|    = A'nin buyuklugu / magnitude of A = sqrt(sum(ai^2))
# ──────────────────────────────────────────────────────────────────────────────


def dot_product(a: list, b: list) -> float:
    """
    TR: Iki vektorun nokta carpimi.
        Her pozisyondaki elemanlari carp ve topla.
    EN: Dot product of two vectors.
        Multiply elements at each position and sum.
    """
    return sum(ai * bi for ai, bi in zip(a, b))


def magnitude(v: list) -> float:
    """
    TR: Vektorun buyuklugu (Euclidean norm / L2 norm).
        Her elemanin karesini al, topla, karekoku cek.
    EN: Vector magnitude (Euclidean norm / L2 norm).
        Square each element, sum, take square root.
    """
    return math.sqrt(sum(vi ** 2 for vi in v))


def cosine_similarity_manual(a: list, b: list) -> float:
    """
    TR: Formulu elle uygula.
    EN: Apply the formula manually.
    """
    numerator = dot_product(a, b)
    denominator = magnitude(a) * magnitude(b)
    if denominator == 0:
        return 0.0
    return numerator / denominator


def cosine_similarity_numpy(a: list, b: list) -> float:
    """
    TR: NumPy ile hesapla (gercek projede kullanilan yontem).
    EN: Calculate with NumPy (method used in the real project).
    """
    va = np.array(a, dtype=np.float32)
    vb = np.array(b, dtype=np.float32)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))


def explain_step_by_step(a: list, b: list, name_a: str = "A", name_b: str = "B"):
    print(f"\n  Vektor {name_a} / Vector {name_a}: {a}")
    print(f"  Vektor {name_b} / Vector {name_b}: {b}")

    dp = dot_product(a, b)
    mag_a = magnitude(a)
    mag_b = magnitude(b)
    result = dp / (mag_a * mag_b) if mag_a * mag_b else 0

    print(f"\n  Adim 1 / Step 1 -- Nokta Carpim / Dot Product:")
    terms = " + ".join(f"({ai}x{bi})" for ai, bi in zip(a, b))
    print(f"    {terms} = {dp:.4f}")

    print(f"\n  Adim 2 / Step 2 -- Buyuklukler / Magnitudes:")
    print(f"    |{name_a}| = sqrt({' + '.join(f'{ai}^2' for ai in a)}) = {mag_a:.4f}")
    print(f"    |{name_b}| = sqrt({' + '.join(f'{bi}^2' for bi in b)}) = {mag_b:.4f}")

    print(f"\n  Adim 3 / Step 3 -- Bolum / Division:")
    print(f"    {dp:.4f} / ({mag_a:.4f} x {mag_b:.4f}) = {result:.4f}")

    numpy_result = cosine_similarity_numpy(a, b)
    match = "OK DOGRU / CORRECT" if abs(result - numpy_result) < 1e-5 else "!! HATA / ERROR"
    print(f"\n  NumPy sonucu / result: {numpy_result:.4f}  {match}")
    return result


if __name__ == "__main__":
    print("=" * 60)
    print("  HAFTA 2 / WEEK 2 -- Cosine Similarity Sifirdan / From Scratch")
    print("=" * 60)

    # ── Basit 2D ornekler / Simple 2D examples ─────────────────────────────
    print("\n[ORNEK 1]: Ayni yon / Same direction (benzerlik=1)")
    explain_step_by_step([1, 0], [1, 0], "A", "B")

    print("\n[ORNEK 2]: Dik aci / Perpendicular (benzerlik=0)")
    explain_step_by_step([1, 0], [0, 1], "A", "B")

    print("\n[ORNEK 3]: Benzer vektorler / Similar vectors")
    explain_step_by_step([3, 1], [2, 1], "A", "B")

    print("\n[ORNEK 4]: Kucuk boyutlu vektorler / Small dimensional vectors")
    explain_step_by_step([0.8, 0.6, 0.0], [0.7, 0.7, 0.1], "A", "B")

    # ── Yorum / Interpretation ──────────────────────────────────────────────
    print("\n" + "-" * 60)
    print("  YORUM / INTERPRETATION:")
    print("-" * 60)
    print("   1.0  = Tamamen ayni anlam / Exactly same meaning")
    print("   0.9+ = Cok benzer / Very similar")
    print("   0.7+ = Benzer / Similar")
    print("   0.5- = Alakasiz / Unrelated")
    print("   0.0  = Hic ilgisi yok / No relation")
    print("  -1.0  = Zit anlam / Opposite meaning")

    print("\nOK Cosine similarity anlasildi / Cosine similarity understood!")

    # ── GOREV / TASK ──────────────────────────────────────────────────────────
    # TR: Kendi vektorlerini olustur ve src/retrieval.py icindeki
    #     cosine_similarity() fonksiyonuyla karsilastir.
    # EN: Create your own vectors and compare with the
    #     cosine_similarity() function inside src/retrieval.py.
