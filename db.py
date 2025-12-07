import sqlite3
import numpy as np

conn = sqlite3.connect("rag.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY,
    content TEXT,
    embedding BLOB
)
""")
conn.commit()

def insert_embedding(text, embedding):
    cursor.execute(
        "INSERT INTO embeddings (content, embedding) VALUES (?, ?)",
        (text, embedding.tobytes())
    )
    conn.commit()

def fetch_all():
    cursor.execute("SELECT content, embedding FROM embeddings")
    rows = cursor.fetchall()
    return [(r[0], np.frombuffer(r[1], dtype=np.float32)) for r in rows]
