import os
from src.database import init_db, insert_chunk, clear_db, chunk_count

DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "docs")
CHUNK_SIZE = 400


def read_documents(docs_dir: str = DOCS_DIR) -> list[dict]:
    docs = []
    for filename in sorted(os.listdir(docs_dir)):
        if filename.endswith(".txt"):
            path = os.path.join(docs_dir, filename)
            with open(path, "r", encoding="utf-8") as f:
                docs.append({"source": filename, "content": f.read()})
    return docs


def split_into_chunks(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""
    for para in paragraphs:
        if len(current) + len(para) + 2 <= chunk_size:
            current = (current + "\n\n" + para).strip()
        else:
            if current:
                chunks.append(current)
            current = para
    if current:
        chunks.append(current)
    return chunks


def ingest_documents(emb_client=None, force: bool = False):
    init_db()

    if chunk_count() > 0 and not force:
        return

    if force:
        clear_db()

    # Import here to avoid circular deps when called without client
    if emb_client is None:
        from src.foundry_client import get_embedding_client
        emb_client = get_embedding_client()

    docs = read_documents()
    total = 0
    for doc in docs:
        chunks = split_into_chunks(doc["content"])
        for i, chunk in enumerate(chunks):
            resp = emb_client.generate_embedding(chunk)
            embedding = resp.data[0].embedding
            insert_chunk(doc["source"], i, chunk, embedding)
            total += 1

    print(f"[Ingest] Done — {total} chunks from {len(docs)} documents.")


if __name__ == "__main__":
    ingest_documents(force=True)
