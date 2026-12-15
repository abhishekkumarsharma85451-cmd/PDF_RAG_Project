# PDF RAG Chatbot

A local PDF question-answering application using Streamlit, Sentence Transformers,
ChromaDB and Ollama.

## 1. Create and activate a virtual environment

Windows:
```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install Python dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Install and start Ollama

Install Ollama from https://ollama.com/download

Then, in a terminal:
```bash
ollama pull llama3.2:1b
```

Keep the Ollama service running while using the app.

## 4. Run Streamlit

```bash
streamlit run app.py
```

Upload a text-based PDF, click **Process PDF**, then ask a question.

## Notes

- The first embedding-model use downloads `all-MiniLM-L6-v2`.
- The first run may take longer because the embedding model is downloaded.
- Scanned/image-only PDFs need OCR; OCR is not included in this starter.
- ChromaDB persists indexed chunks in `chroma_db/`.
- Documents are filtered by their uploaded filename during retrieval.
- If you upload a revised PDF with the same filename, old chunks with that
  filename remain in the database. Clear `chroma_db/` to reset the index.
