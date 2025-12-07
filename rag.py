import numpy as np
from sentence_transformers import SentenceTransformer
from db import fetch_all
import ollama

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(query, k=3):
    q_emb = model.encode(query)
    rows = fetch_all()

    scores = []
    for text, emb in rows:
        sim = np.dot(q_emb, emb) / (np.linalg.norm(q_emb) * np.linalg.norm(emb))
        scores.append((sim, text))

    scores.sort(reverse=True)
    return [x[1] for x in scores[:k]]

def generate_answer(query):
    context = "\n".join(retrieve(query))

    prompt = f"""
You are a helpful assistant. Answer strictly from the context.

Context:
{context}

Question:
{query}
"""

    res = ollama.chat(
        model="phi3",
        messages=[{"role":"user","content":prompt}]
    )

    return res["message"]["content"], context
