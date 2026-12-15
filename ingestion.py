from pathlib import Path
from pypdf import PdfReader
from fixed_ingestion import chunk_text
from embeddings import embed_texts
from vector_store import add_chunks

def ingest_pdf(file_path: str, source: str | None = None) -> int:
    """Extract a PDF, split it into chunks, embed them and store them."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    reader = PdfReader(str(path))
    page_texts = []
    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""
        if page_text.strip():
            page_texts.append(f"[Page {page_number}] {page_text}")

    full_text = "\n".join(page_texts)
    if not full_text.strip():
        raise ValueError("No extractable text found. The PDF may be scanned; OCR is not included.")

    chunks = chunk_text(full_text)
    if not chunks:
        raise ValueError("No text chunks were created from this PDF.")

    embeddings = embed_texts(chunks)
    add_chunks(
        chunks=chunks,
        embeddings=embeddings,
        source=source or path.name,
    )
    return len(chunks)
