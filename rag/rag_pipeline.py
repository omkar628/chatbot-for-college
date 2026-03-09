from google import genai
from config import GEMINI_API_KEY
from .faiss_loader import load_vector_db

client = None
vector_db = None

def _init():
    global client, vector_db

    if client is None:
        client = genai.Client(api_key=GEMINI_API_KEY)

    if vector_db is None:
        vector_db = load_vector_db()


def ask_question(question):
    _init()

    docs = vector_db.similarity_search(question, k=3)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an AI assistant for YCCE college.

Use ONLY the context below to answer.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text