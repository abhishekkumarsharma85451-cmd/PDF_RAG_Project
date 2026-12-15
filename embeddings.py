from functools import lru_cache
from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
QUERY_EMBEDDING_CACHE_SIZE = 256

@lru_cache(maxsize=1)
def _get_model():
    return SentenceTransformer(EMBEDDING_MODEL)

@lru_cache(maxsize=QUERY_EMBEDDING_CACHE_SIZE)
def _embed_query_cached(text: str) -> tuple[float, ...]:
    vector = _get_model().encode(
        [text],
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return tuple(vector[0].tolist())

def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []
    vectors = _get_model().encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return vectors.tolist()

def embed_query(text: str) -> list[float]:
    return list(_embed_query_cached(text))
