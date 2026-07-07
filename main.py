import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from src.foundry_client import get_embedding_client, get_chat_client
from src.ingest import ingest_documents
from src.retrieval import find_relevant_chunks
from src.llm import generate_answer


def main():
    print("=== Local RAG AI Assistant (Microsoft Foundry Local) ===")

    print("Loading models...")
    emb_client = get_embedding_client()
    chat_client = get_chat_client()

    print("Ingesting documents into knowledge base...")
    ingest_documents(emb_client=emb_client)
    print("Ready! Type your question (or 'quit' to exit).\n")

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        chunks = find_relevant_chunks(emb_client, question, top_k=3)
        answer = generate_answer(chat_client, question, chunks)
        print(f"\nAssistant: {answer}\n")
        if chunks:
            print("Sources:", ", ".join(c["source"] for c in chunks))
            print()


if __name__ == "__main__":
    main()
