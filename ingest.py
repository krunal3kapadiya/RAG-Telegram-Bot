from sentence_transformers import SentenceTransformer
from db import insert_embedding
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

for file in os.listdir("docs"):
    with open("docs/" + file, "r") as f:
        text = f.read()
        chunks = text.split("\n")

        for chunk in chunks:
            if len(chunk) > 10:
                emb = model.encode(chunk)
                insert_embedding(chunk, emb)
