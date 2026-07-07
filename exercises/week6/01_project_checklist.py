"""
Hafta 6, Egzersiz 1: Proje Kontrol Listesi / Week 6, Exercise 1: Project Checklist
====================================================================================
Projenin tum bilesenlerinin tam ve calisir durumda oldugunu dogrula.
Verify that all project components are complete and functional.

Foundry Local GEREKTIRMEZ / Does NOT require Foundry Local
Calisma suresi / Runtime: ~2s
"""

import glob
import os
import sqlite3

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def check(ok, label, hint=""):
    status = "[OK]" if ok else "[!!]"
    print(f"  {status} {label}")
    if not ok and hint:
        print(f"       -> {hint}")
    return ok


def section(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def main():
    print("=" * 60)
    print("HAFTA 6 - EGZERSIZ 1: Proje Kontrol Listesi")
    print("           Project Checklist")
    print("=" * 60)
    print(f"  Proje dizini / Root: {BASE}")

    score = 0
    total = 0

    # ----- 1. Egzersiz dosyalari / Exercise files -----
    section("1. EGZERSIZ DOSYALARI / EXERCISE FILES")
    exercise_files = [
        ("exercises/week1/01_hello_foundry.py",     "W1-01: Hello Foundry"),
        ("exercises/week1/02_rag_roleplay.py",      "W1-02: RAG Roleplay"),
        ("exercises/week1/03_project_structure.py", "W1-03: Project Structure"),
        ("exercises/week2/01_embedding_demo.py",    "W2-01: Embedding Demo"),
        ("exercises/week2/02_cosine_similarity.py", "W2-02: Cosine Similarity"),
        ("exercises/week2/03_sqlite_sandbox.py",    "W2-03: SQLite Sandbox"),
        ("exercises/week2/04_prompt_engineering.py","W2-04: Prompt Engineering"),
        ("exercises/week3/01_document_chunker.py",  "W3-01: Document Chunker"),
        ("exercises/week3/02_embed_and_store.py",   "W3-02: Embed and Store"),
        ("exercises/week3/03_retrieval_function.py","W3-03: Retrieval Function"),
        ("exercises/week4/01_llm_warmup.py",        "W4-01: LLM Warmup"),
        ("exercises/week4/02_rag_pipeline.py",      "W4-02: RAG Pipeline"),
        ("exercises/week4/03_cli_chatbot.py",       "W4-03: CLI Chatbot"),
        ("exercises/week5/01_functional_test.py",   "W5-01: Functional Test"),
        ("exercises/week5/02_performance_test.py",  "W5-02: Performance Test"),
        ("exercises/week6/01_project_checklist.py", "W6-01: This file"),
    ]
    for rel_path, label in exercise_files:
        ok = check(os.path.exists(os.path.join(BASE, rel_path)), label,
                   f"Create: {rel_path}")
        score += int(ok)
        total += 1

    # ----- 2. Kaynak kod / Source code -----
    section("2. KAYNAK KOD / SOURCE CODE (src/)")
    src_files = [
        ("src/database.py",      "src/database.py"),
        ("src/foundry_client.py","src/foundry_client.py"),
        ("src/ingest.py",        "src/ingest.py"),
        ("src/retrieval.py",     "src/retrieval.py"),
        ("src/llm.py",           "src/llm.py"),
        ("app.py",               "app.py (Streamlit main)"),
    ]
    for rel_path, label in src_files:
        ok = check(os.path.exists(os.path.join(BASE, rel_path)), label)
        score += int(ok)
        total += 1

    # ----- 3. Veritabani / Database -----
    section("3. VERITABANLARI / DATABASES")

    # Egzersiz DB / Exercise DB (Week 4 pipeline creates this)
    ex_db = os.path.join(BASE, "rag_pipeline_demo.db")
    if os.path.exists(ex_db):
        conn = sqlite3.connect(ex_db)
        count = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        conn.close()
        ok = check(count > 0, f"rag_pipeline_demo.db ({count} chunk)")
    else:
        ok = check(False, "rag_pipeline_demo.db",
                   "Run: exercises/week4/02_rag_pipeline.py")
    score += int(ok)
    total += 1

    # Ana uygulama DB / Main app DB (app.py creates this)
    app_db = os.path.join(BASE, "knowledge_base.db")
    if os.path.exists(app_db):
        try:
            conn = sqlite3.connect(app_db)
            count2 = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
            conn.close()
            ok2 = check(count2 > 0, f"knowledge_base.db ({count2} chunk)")
        except Exception:
            ok2 = check(False, "knowledge_base.db",
                        "Run: streamlit run app.py and wait for ingest")
    else:
        ok2 = check(False, "knowledge_base.db",
                    "Run: streamlit run app.py to create the main knowledge base")
    score += int(ok2)
    total += 1

    # ----- 4. Kilavuz / Handbook -----
    section("4. KILAVUZ / HANDBOOK")
    handbook_files = [
        ("handbook/week1_rag_foundations.md",     "Week 1 Handbook"),
        ("handbook/week2_embeddings_sqlite.md",   "Week 2 Handbook"),
        ("handbook/week3_ingestion_retrieval.md", "Week 3 Handbook"),
        ("handbook/week4_llm_integration.md",     "Week 4 Handbook"),
        ("handbook/week5_testing_evaluation.md",  "Week 5 Handbook"),
        ("handbook/week6_documentation.md",       "Week 6 Handbook"),
        ("handbook/glossary.md",                  "Glossary"),
    ]
    for rel_path, label in handbook_files:
        ok = check(os.path.exists(os.path.join(BASE, rel_path)), label)
        score += int(ok)
        total += 1

    # ----- 5. Quizler / Quizzes -----
    section("5. QUIZLER / QUIZZES")
    quiz_files = [
        ("tests/week1_quiz.md",           "Week 1 Quiz"),
        ("tests/week2_quiz.md",           "Week 2 Quiz"),
        ("tests/week3_quiz.md",           "Week 3 Quiz"),
        ("tests/week4_quiz.md",           "Week 4 Quiz"),
        ("tests/week5_quiz.md",           "Week 5 Quiz"),
        ("tests/week6_quiz.md",           "Week 6 Quiz"),
        ("tests/answers/week1_answers.md","Week 1 Answers"),
        ("tests/answers/week2_answers.md","Week 2 Answers"),
        ("tests/answers/week3_answers.md","Week 3 Answers"),
        ("tests/answers/week4_answers.md","Week 4 Answers"),
        ("tests/answers/week5_answers.md","Week 5 Answers"),
        ("tests/answers/week6_answers.md","Week 6 Answers"),
    ]
    for rel_path, label in quiz_files:
        ok = check(os.path.exists(os.path.join(BASE, rel_path)), label)
        score += int(ok)
        total += 1

    # ----- 6. Dokumantasyon / Documentation -----
    section("6. DOKUMANTASYON / DOCUMENTATION")
    doc_files = [
        ("docs/project_report_template.md","Project Report Template"),
        ("docs/presentation_guide.md",     "Presentation Guide"),
        ("README.md",                      "README.md"),
    ]
    for rel_path, label in doc_files:
        ok = check(os.path.exists(os.path.join(BASE, rel_path)), label)
        score += int(ok)
        total += 1

    # ----- 7. Streamlit sayfalari / Streamlit pages -----
    section("7. STREAMLIT SAYFALARI / STREAMLIT PAGES")
    pages_dir = os.path.join(BASE, "pages")
    page_files = [os.path.basename(f) for f in glob.glob(os.path.join(pages_dir, "*.py"))]
    for suffix, label in [
        ("Home.py",       "Home page"),
        ("Learn.py",      "Learn page"),
        ("Exercises.py",  "Exercises page"),
        ("Quiz.py",       "Quiz page"),
        ("Evaluation.py", "Evaluation page"),
    ]:
        found = any(suffix in p for p in page_files)
        ok = check(found, label)
        score += int(ok)
        total += 1

    # ----- Sonuc / Final score -----
    pct = int(score / total * 100)
    section(f"SONUC / SCORE: {score}/{total} ({pct}%)")

    if pct == 100:
        print("  [MUKEMMEL] Proje eksiksiz! Sunum icin hazir.")
        print("  [PERFECT] Project complete! Ready for presentation.")
    elif pct >= 80:
        print(f"  [IYI] Neredeyse tamam. {total - score} eksik dosya.")
        print(f"  [GOOD] Almost done. {total - score} missing files.")
    elif pct >= 60:
        print(f"  [ILERLEME] {score}/{total} tamamlandi. Devam et!")
        print(f"  [PROGRESS] {score}/{total} complete. Keep going!")
    else:
        print(f"  [BASLANGIC] Cok is var. Adim adim ilerle.")
        print(f"  [STARTING] Much work ahead. Go step by step.")

    print("\nGOREV / TASK " + "=" * 46)
    print("""
  1. TAMAMLA: [!!] olan tum dosyalari olustur veya calistir.
     COMPLETE: Create or run all files marked [!!].

  2. DOGRULA: Streamlit'te tum sayfalar calisiyor mu?
     VERIFY: Do all pages work in Streamlit?

  3. HAZIRLA: docs/project_report_template.md dosyasini doldur.
     PREPARE: Fill in docs/project_report_template.md.

  4. PRATIK YAP: Sunumunu bir arkadasina anlat.
     PRACTICE: Present your project to a classmate.

  [TEBRIKLER] Eger buraya ulasabiliyorsan, projeyi tamamladin!
  [CONGRATS] If you can reach here, you have completed the project!
""")


if __name__ == "__main__":
    main()
