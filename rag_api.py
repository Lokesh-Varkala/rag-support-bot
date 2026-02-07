from fastapi import FastAPI
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

print("Loading model and index...")

app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("index.faiss")
chunks = np.load("chunks.npy", allow_pickle=True)

print("Ready.")

@app.get("/ask")
def ask(q: str):
    q_vec = model.encode([q])
    D, I = index.search(q_vec, 3)

    context = "\n\n".join(chunks[i] for i in I[0])

    return {
        "question": q,
        "retrieved_context": context[:600],
        "note": "RAG retrieval result"
    }
