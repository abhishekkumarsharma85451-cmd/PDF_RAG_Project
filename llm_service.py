import os

from ollama import Client

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")

SYSTEM_INSTRUCTIONS = """
You are a helpful assistant that answers questions about an uploaded PDF.
Use only the supplied document context to answer.
If the context does not contain the answer, say that the information was not
found in the uploaded document. Do not invent facts.
"""

def generate_answer(question: str, context_chunks: list[str]) -> str:
    if not context_chunks:
        return "I could not find relevant information in the uploaded document."

    context = "\n\n---\n\n".join(context_chunks)
    prompt = f"""
DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Answer clearly and concisely using the document context. Mention when the
document does not provide enough information.
"""
    client = Client(host=OLLAMA_HOST)
    response = client.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTIONS},
            {"role": "user", "content": prompt},
        ],
    )
    return response.message.content
