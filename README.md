# Local RAG AI Assistant with Microsoft Foundry Local

[![CI](https://github.com/07enesavci/foundry-local-rag-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/07enesavci/foundry-local-rag-assistant/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/github/license/07enesavci/foundry-local-rag-assistant)](LICENSE)
[![Release](https://img.shields.io/github/v/release/07enesavci/foundry-local-rag-assistant?sort=semver)](https://github.com/07enesavci/foundry-local-rag-assistant/releases)

A fully offline Q&A chatbot built with the RAG (Retrieval-Augmented Generation) pattern, powered by Microsoft Foundry Local. No internet connection required after initial model download.

**Features:**
- 🔌 100% offline inference — no cloud API calls, no data leaves the machine
- 🌐 TR/EN language toggle — UI and LLM answers switch language together
- 📚 13-document knowledge base — RAG/AI concepts plus world history, geography, culture, science, and a dedicated Turkey document
- 🎯 Relevance-threshold filtering — out-of-scope questions get a deterministic "I don't know" instead of a hallucinated guess
- 📖 A full 6-week learning curriculum (exercises, handbook, quizzes) alongside the app itself

## Architecture

The app follows the four layers described in the project brief: a client interface, a pipeline layer that orchestrates retrieval + generation, a data layer (SQLite), and an AI layer (Foundry Local).

```
┌─────────────────────────────────────────────────────────────────────┐
│  Client interface   Streamlit UI (app.py)  or  CLI (main.py)        │
└───────────────────────────────┬───────────────────────────────────┘
                                 │ user question
                                 ▼
┌─────────────────────────────────────────────────────────────────────┐
│  Pipeline layer     src/retrieval.py + src/llm.py                    │
│                                                                       │
│   1. RETRIEVE  ── embed the question (qwen3-embedding-0.6b)          │
│                 ── cosine-similarity search against every stored     │
│                    chunk (src/database.py)                          │
│                 ── keep top-3 chunks, but only if score >= 0.5       │
│                    (MIN_RELEVANCE_SCORE) — otherwise: no chunks      │
│                                                                       │
│   2. AUGMENT   ── build a prompt: system instructions (TR/EN) +      │
│                    the retrieved chunks (with source names) +        │
│                    the user's question                              │
│                                                                       │
│   3. GENERATE  ── send the prompt to phi-3.5-mini, get an answer     │
│                    grounded only in the supplied context             │
└───────────────────────────────┬──────────────────────┬─────────────┘
                                 │                      │
                                 ▼                      ▼
┌───────────────────────────────────────┐  ┌───────────────────────────┐
│  Data layer   knowledge_base.db        │  │  AI layer                 │
│  SQLite table `documents`:             │  │  Microsoft Foundry Local  │
│  id · source · chunk_index · content · │  │  runtime, fully on-device │
│  embedding (JSON-encoded vector)       │  │  (CPU, no cloud calls)    │
└───────────────────────────────────────┘  └───────────────────────────┘
```

### Example walkthrough

1. User asks: *"Türkiye Cumhuriyeti'ni kim kurdu?"*
2. The question is embedded, compared against every chunk in `knowledge_base.db`. The top match is `turkey_history_geography_and_culture.txt` (cosine similarity ≈ 0.54) — above the 0.5 threshold, so it's kept.
3. The chunk's text (which mentions Mustafa Kemal Atatürk founding the Republic in 1923) is inserted into the prompt as context, alongside a Turkish system instruction.
4. `phi-3.5-mini` generates an answer in Turkish, grounded in that chunk, and the UI shows it together with the source document and match score.
5. If instead the user asks something outside the knowledge base (e.g. *"What is the population of Mars?"*), no chunk clears the relevance threshold, and the app returns the fixed "I don't have that information" message — without ever calling the LLM to improvise.

## Technologies

| Component | Technology |
|-----------|-----------|
| Local LLM Runtime | Microsoft Foundry Local |
| Chat Model | Phi-3.5 Mini (3.8B) |
| Embedding Model | Qwen3-Embedding-0.6b |
| Vector Storage | SQLite |
| Web UI | Streamlit |
| Language | Python 3.11+ |

## Setup

### 1. Install Foundry Local

**Windows:**
```
winget install Microsoft.FoundryLocal
```

**macOS:**
```
brew install microsoft/foundry-local/foundry-local
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

## Running the App

### Web UI (Streamlit) - Recommended

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

### Command Line Interface

```bash
python main.py
```

## Adding Your Own Documents

1. Place `.txt` files in the `docs/` folder
2. Run the app and click **Re-ingest Documents** in the sidebar (or restart `main.py`)
3. Your documents are now searchable

## Project Structure

```
├── app.py                    # Streamlit web UI (RAG Chatbot, TR/EN toggle)
├── main.py                   # CLI entry point
├── requirements.txt          # Python dependencies
├── docs/                     # Knowledge base (13 .txt files) + templates
│   ├── rag_explained.txt, foundry_local_guide.txt, embeddings_and_vector_search.txt,
│   │   prompt_engineering_guide.txt, python_basics.txt        (core RAG/AI concepts)
│   ├── world_history_*.txt, world_geography_and_landmarks.txt,
│   │   world_cultures_religions_and_languages.txt, science_and_inventions_history.txt,
│   │   arts_literature_and_philosophy.txt, general_knowledge_and_space.txt
│   ├── turkey_history_geography_and_culture.txt
│   ├── project_report_template.md
│   └── presentation_guide.md
├── src/
│   ├── database.py           # SQLite operations
│   ├── ingest.py             # Document chunking & embedding
│   ├── retrieval.py          # Cosine similarity search + relevance threshold
│   ├── llm.py                # Foundry Local LLM integration (TR/EN prompts)
│   └── foundry_client.py     # Foundry SDK wrapper
├── exercises/                # 16 standalone learning scripts
│   ├── week1/  (3 scripts)   # RAG & Foundry Local
│   ├── week2/  (4 scripts)   # Embedding & SQLite
│   ├── week3/  (3 scripts)   # Ingest & Retrieval
│   ├── week4/  (3 scripts)   # LLM & RAG Pipeline
│   ├── week5/  (2 scripts)   # Testing & Evaluation
│   └── week6/  (1 script)    # Documentation & Checklist
├── handbook/                 # Bilingual TR/EN reference guides
│   ├── week1_rag_foundations.md
│   ├── week2_embeddings_sqlite.md
│   ├── week3_ingestion_retrieval.md
│   ├── week4_llm_integration.md
│   ├── week5_testing_evaluation.md
│   ├── week6_documentation.md
│   └── glossary.md           # 35+ terms with TR/EN definitions
├── pages/                    # Streamlit multi-page app
│   ├── 0_🏠_Home.py           # Curriculum overview
│   ├── 1_📖_Learn.py          # Interactive learning (Weeks 1-6)
│   ├── 2_🔬_Exercises.py      # Run scripts from browser
│   ├── 3_📊_Quiz.py           # 38 questions with instant feedback
│   └── 4_📋_Evaluation.py     # Project status & test dashboard
├── tests/                    # Quiz files and answer keys
│   ├── week1_quiz.md .. week6_quiz.md
│   └── answers/
│       └── week1_answers.md .. week6_answers.md
├── knowledge_base.db         # Auto-generated, gitignored (main app)
└── rag_pipeline_demo.db      # Auto-generated, gitignored (Week 4 exercise)
```

## How RAG Works in This Project

1. **Ingest**: Documents in `docs/` are split into paragraphs and embedded using `qwen3-embedding-0.6b` via Foundry Local. Embeddings are stored in SQLite.

2. **Retrieve**: When a user asks a question, the question is embedded and compared to all stored embeddings using cosine similarity. The top-3 most similar chunks are selected, but only if their score clears a relevance threshold (`MIN_RELEVANCE_SCORE = 0.5` in `src/retrieval.py`) — otherwise the question is treated as out-of-scope and answered with a deterministic "I don't know" instead of a guess.

3. **Generate**: The retrieved chunks + question are sent to `phi-3.5-mini` running locally. The model generates an answer grounded in the retrieved context, in whichever language (TR/EN) is selected in the sidebar toggle — the system prompt, the answer language, and the "no info" fallback message all switch together.

> **Note:** phi-3.5-mini is a small (3.8B parameter) model chosen to run entirely on CPU. It follows instructions and cites sources reliably, but its Turkish fluency is occasionally less polished than a larger model's. A bigger chat model (e.g. `phi-4`) can be swapped in via `CHAT_MODEL_ALIAS` in `src/foundry_client.py` for better fluency, at the cost of slower inference.

---

## Summer School Curriculum

This repository is the complete project for the Microsoft Summer School 2026 Local RAG AI Assistant program (6 weeks).

### Phase 1 — Foundational Learning (Weeks 1-2)

**Week 1: RAG Concept & Local AI Setup**

```bash
python exercises/week1/01_hello_foundry.py      # First LLM call with Foundry Local
python exercises/week1/02_rag_roleplay.py       # Simulate RAG manually (no LLM)
python exercises/week1/03_project_structure.py  # Explore Python project layout
```

**Week 2: Embeddings, SQLite & Prompt Engineering**

```bash
python exercises/week2/01_embedding_demo.py     # Embedding similarity matrix
python exercises/week2/02_cosine_similarity.py  # Cosine similarity from scratch
python exercises/week2/03_sqlite_sandbox.py     # SQLite database practice
python exercises/week2/04_prompt_engineering.py # 3 prompt strategies compared
```

### Phase 2 — Project Implementation (Weeks 3-4)

**Week 3: Data Ingestion & Retrieval Pipeline**

```bash
python exercises/week3/01_document_chunker.py   # 3 chunking strategies compared
python exercises/week3/02_embed_and_store.py    # Embed chunks, store in SQLite
python exercises/week3/03_retrieval_function.py # Cosine similarity retrieval
```

**Week 4: LLM Integration & Application Assembly**

```bash
python exercises/week4/01_llm_warmup.py         # phi-3.5-mini, 3 system prompts
python exercises/week4/02_rag_pipeline.py       # Full Chunk→Embed→Store→Retrieve→Generate
python exercises/week4/03_cli_chatbot.py        # CLI chatbot with source citation
```

### Phase 3 — Testing, Evaluation & Documentation (Weeks 5-6)

**Week 5: System Testing & Evaluation**

```bash
python exercises/week5/01_functional_test.py    # 5 answerable + 3 unanswerable + edge cases
python exercises/week5/02_performance_test.py   # Measure embed/search/generate timing
```

**Week 6: Documentation & Final Presentation**

```bash
python exercises/week6/01_project_checklist.py  # Verify all project components (~2s, no Foundry)
```

> **Windows tip:** Set `PYTHONIOENCODING=utf-8` in your terminal for correct output encoding.

### Streamlit Learning Pages

Start the app with `streamlit run app.py` and use the sidebar to navigate:

| Page | Description |
|------|-------------|
| 🤖 RAG Assistant | Main chatbot (default) |
| 📖 Learn | Interactive TR/EN learning module for Weeks 1-6 |
| 🔬 Exercises | Run all 16 exercise scripts directly from the browser |
| 📊 Quiz | 38 questions (5 MC + 2 open-ended per week), instant feedback |
| 📋 Evaluation | Project status checklist, functional test, performance dashboard |

### Student Handbook

Bilingual (TR/EN) reference guides in `handbook/`:

- `week1_rag_foundations.md` — RAG, Foundry Local, Python project structure
- `week2_embeddings_sqlite.md` — Embeddings, Cosine Similarity, SQLite, Prompt Engineering
- `week3_ingestion_retrieval.md` — Chunking, Ingest pipeline, Retrieval function
- `week4_llm_integration.md` — LLM integration, Chat API, full pipeline
- `week5_testing_evaluation.md` — Functional testing, performance measurement, debugging
- `week6_documentation.md` — Project report, README, presentation guide
- `glossary.md` — 35+ terms with TR/EN definitions

### Quizzes & Answer Keys

Printable assessments in `tests/`:

- `weekN_quiz.md` (N=1..6) — 5 MC + 2 open-ended questions each
- `tests/answers/weekN_answers.md` — Answer keys with explanations and rubrics

### Project Documentation Templates

- `docs/project_report_template.md` — 8-section report template (fill in the blanks)
- `docs/presentation_guide.md` — 5-minute presentation script with timing

---

## Program Origin

This project was built for a Microsoft AI Innovators / Summer School internship: a one-month program guiding students through building a fully offline Q&A assistant with Foundry Local, following the RAG pattern (retrieve → augment → generate). It's inspired by the Microsoft Tech Community walkthrough ["Building Your First Local RAG Application with Foundry Local"](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968).

The brief asked for: a 5–10 document knowledge base, a chunk/embed/store ingestion pipeline, cosine-similarity retrieval, an on-device chat model that answers only from retrieved context (with source citations and a graceful "I don't know" fallback), a working UI (CLI or web), functional + performance testing, and project documentation. This repo covers all of those (13 documents, Streamlit + CLI, relevance-threshold fallback, `exercises/week5/` functional & performance tests, this README) plus a full supplementary 6-week learning curriculum (`exercises/`, `handbook/`, `tests/`, and the Streamlit `Learn`/`Quiz`/`Evaluation` pages) that goes beyond the minimum deliverable.

## Team

Built by Enes Avcı ([@07enesavci](https://github.com/07enesavci)) during Microsoft Summer School 2026.
