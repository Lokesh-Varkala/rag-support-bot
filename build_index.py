from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Reading data...")
text = open("data.txt", encoding="utf-8").read()

print("Chunking text...")
chunks = [text[i:i+500] for i in range(0, len(text), 500)]

print("Total chunks:", len(chunks))

print("Creating embeddings...")
embeddings = model.encode(chunks)

dim = embeddings.shape[1]

print("Building FAISS index...")
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

faiss.write_index(index, "index.faiss")
np.save("chunks.npy", chunks)

print("✅ Index built and saved")
