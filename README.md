# PDF RAG Chatbot

A PDF question-answering application using Streamlit, Sentence Transformers,
ChromaDB and OpenAI.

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

## 3. Configure OpenAI

Set your API key in the environment:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

The default model is `gpt-4o-mini`. Override it with `OPENAI_MODEL` if needed.

## 4. Run Streamlit

```bash
streamlit run app.py
```

Upload a text-based PDF, click **Process PDF**, then ask a question.

## Notes

- The first embedding-model use downloads `all-MiniLM-L6-v2`.
- The first run may take longer because the embedding model is downloaded.
- Scanned/image-only PDFs need OCR; OCR is not included in this starter.
- ChromaDB persists indexed chunks in `chroma_db/` by default. Set `CHROMA_PATH`
  to use a different directory.
- Documents are filtered by their uploaded filename during retrieval.
- If you upload a revised PDF with the same filename, old chunks with that
  filename remain in the database. Clear `chroma_db/` to reset the index.

## Deploy to Render

The repository includes a Render Blueprint. Create a Blueprint from this GitHub
repository, set `OPENAI_API_KEY`, and deploy. The service stores its ChromaDB
index on a persistent disk.
