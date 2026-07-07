"""
HAFTA 1 - EGZERSİZ 3: Python Proje Yapısı
WEEK 1  - EXERCISE 3: Python Project Structure

TR: İyi bir Python projesinin nasıl düzenlenmesi gerektiğini göster.
    Modüller, import'lar ve __main__ kullanımını incele.
EN: Show how a good Python project should be organized.
    Explore modules, imports, and __main__ usage.
"""

import os
import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def show_project_tree(root: str, indent: int = 0, skip: list = None):
    """
    TR: Proje dizin ağacını göster (venv ve __pycache__ hariç).
    EN: Show project directory tree (excluding venv and __pycache__).
    """
    if skip is None:
        skip = ["venv", "__pycache__", ".git", ".claude", "knowledge_base.db"]

    try:
        items = sorted(os.listdir(root))
    except PermissionError:
        return

    for item in items:
        if item in skip or item.startswith("."):
            continue
        path = os.path.join(root, item)
        prefix = "    " * indent + ("[DIR] " if os.path.isdir(path) else "[   ] ")
        print(prefix + item)
        if os.path.isdir(path) and indent < 2:
            show_project_tree(path, indent + 1, skip)


def explain_module_system():
    """
    TR: Python'un import sistemini açıkla.
    EN: Explain Python's import system.
    """
    print("\n" + "─" * 60)
    print("  MODÜL SİSTEMİ / MODULE SYSTEM")
    print("─" * 60)

    explanations = {
        "src/database.py":      "SQLite bağlantısı ve DB işlemleri / SQLite connection & DB operations",
        "src/ingest.py":        "Dokümanları okur, chunk'lar, embed eder / Reads docs, chunks, embeds",
        "src/retrieval.py":     "Cosine similarity ile arama yapar / Searches via cosine similarity",
        "src/llm.py":           "LLM'den cevap üretir / Generates answers from LLM",
        "src/foundry_client.py":"Foundry Local SDK sarmalayıcı / Foundry Local SDK wrapper",
        "app.py":               "Streamlit web arayüzü / Streamlit web interface",
        "main.py":              "CLI giriş noktası / CLI entry point",
    }

    for file, desc in explanations.items():
        print(f"\n  [*] {file}")
        print(f"     └─ {desc}")


def demonstrate_imports():
    """
    TR: Import'ların nasıl çalıştığını göster.
    EN: Show how imports work.
    """
    print("\n" + "─" * 60)
    print("  IMPORT NASIL ÇALIŞIR / HOW IMPORTS WORK")
    print("─" * 60)

    print("""
  # Mutlak import (önerilen) / Absolute import (recommended):
  from src.database import get_connection
  from src.retrieval import find_relevant_chunks

  # Bu satır çalışınca Python şunu yapar / When this runs Python:
  # 1. sys.path listesine bakar / Looks at sys.path list
  # 2. 'src' klasörünü bulur / Finds 'src' folder
  # 3. 'database.py' dosyasını yükler / Loads 'database.py'
  # 4. 'get_connection' fonksiyonunu alır / Gets 'get_connection' function
    """)

    print("  sys.path (Python'un arama yolları / Python's search paths):")
    for i, path in enumerate(sys.path[:5]):
        print(f"    [{i}] {path}")


def explain_main_guard():
    """
    TR: if __name__ == '__main__' ne işe yarar?
    EN: What does if __name__ == '__main__' do?
    """
    print("\n" + "─" * 60)
    print("  if __name__ == '__main__' NE İŞE YARAR?")
    print("─" * 60)
    print("""
  TR: Bu satır dosyanın doğrudan mı çalıştırıldığını,
      yoksa başka bir dosyadan import mu edildiğini kontrol eder.

  EN: This line checks whether the file is run directly,
      or imported from another file.

  # database.py dosyasını import ettiğinde / When you import database.py:
  #   __name__ = "src.database"   → if bloğu ÇALIŞMAZ / block does NOT run

  # database.py'yi doğrudan çalıştırdığında / When you run database.py directly:
  #   __name__ = "__main__"       → if bloğu ÇALIŞIR / block RUNS
    """)


if __name__ == "__main__":
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

    print("=" * 60)
    print("  HAFTA 1 / WEEK 1 — Python Proje Yapısı / Project Structure")
    print("=" * 60)

    print("\n[PROJE AGACI / PROJECT TREE]:")
    show_project_tree(project_root)

    explain_module_system()
    demonstrate_imports()
    explain_main_guard()

    print("\n✅ Proje yapısı incelendi / Project structure explored!")

    # ── GÖREV / TASK ─────────────────────────────────────────────────────────
    # TR: src/database.py dosyasını aç ve her fonksiyonun ne yaptığını anla.
    #     Sonra bu scriptte o fonksiyonları import edip çağır.
    # EN: Open src/database.py and understand what each function does.
    #     Then import and call those functions in this script.
