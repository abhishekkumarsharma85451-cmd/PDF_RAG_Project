import os
import tempfile
import streamlit as st  # type: ignore[import-not-found]

from ingestion import ingest_pdf
from retrieval import retrieve_relevant_chunks
from llm_service import generate_answer

st.set_page_config(page_title="AI Document Q&A", page_icon="📚", layout="wide")

st.title("📚 AI Document Q&A")
st.write("Upload your PDF and ask questions using AI.")

st.sidebar.header("Document Upload")
uploaded_file = st.sidebar.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    st.success(f"Uploaded: {uploaded_file.name}")

    if st.sidebar.button("Process PDF", type="primary"):
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.spinner("Extracting, chunking and indexing your PDF..."):
                chunk_count = ingest_pdf(temp_path, source=uploaded_file.name)

            st.session_state["processed_source"] = uploaded_file.name
            st.sidebar.success(
                f"PDF processed successfully! {chunk_count} chunks stored."
            )
        except Exception as exc:
            st.sidebar.error(f"PDF processing failed: {exc}")
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

st.header("Ask Your Question")
question = st.text_input("Enter your question:")

if st.button("Ask AI", type="primary"):
    source = st.session_state.get("processed_source")

    if not question.strip():
        st.warning("Please enter a question.")
    elif not source:
        st.warning("Please upload and process a PDF first.")
    else:
        try:
            with st.spinner("Searching your document and generating an answer..."):
                chunks = retrieve_relevant_chunks(question, source=source, k=4)

                if not chunks:
                    st.info("No relevant text was found in the processed document.")
                else:
                    answer = generate_answer(question, chunks)
                    st.subheader("Answer")
                    st.write(answer)

                    with st.expander("View retrieved context"):
                        for index, chunk in enumerate(chunks, start=1):
                            st.markdown(f"**Chunk {index}**")
                            st.write(chunk)
        except Exception as exc:
            st.error(f"Unable to answer your question: {exc}")

st.sidebar.caption(
    "Cloud RAG pipeline: ChromaDB + Sentence Transformers + OpenAI"
)
