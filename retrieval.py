from embeddings import embed_query
from vector_store import search_chunks

def retrieve_relevant_chunks(question: str, source: str, k: int = 4) -> list[str]:
    """Find the most relevant chunks belonging to the selected PDF."""
    if not question.strip():
        return []
    query_vector = embed_query(question)
    return search_chunks(query_vector, source=source, k=k)
