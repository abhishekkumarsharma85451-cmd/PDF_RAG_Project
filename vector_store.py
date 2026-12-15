import uuid
import os

import chromadb

CHROMA_PATH = os.getenv("CHROMA_PATH", "chroma_db")
COLLECTION_NAME = "pdf_documents"

def _get_collection():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

def add_chunks(chunks: list[str], embeddings: list[list[float]], source: str):
    if len(chunks) != len(embeddings):
        raise ValueError("Each chunk must have exactly one embedding.")

    collection = _get_collection()
    ids = [str(uuid.uuid4()) for _ in chunks]
    metadatas = [{"source": source, "chunk_index": i} for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
    )

def search_chunks(query_embedding: list[float], source: str, k: int = 4) -> list[str]:
    collection = _get_collection()
    if collection.count() == 0:
        return []

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(k, collection.count()),
        where={"source": source},
        include=["documents", "distances"],
    )
    documents = result.get("documents") or [[]]
    return documents[0] if documents else []
