import os
import pickle
import faiss
import numpy as np

from src.embeddings import create_embeddings
from src.config import VECTOR_DB
from sentence_transformers import SentenceTransformer

# Load the embedding model once
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def build_vector_db():

    print("Creating embeddings...")

    chunks, embeddings = create_embeddings()

    os.makedirs(VECTOR_DB, exist_ok=True)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    faiss.write_index(
        index,
        os.path.join(VECTOR_DB, "faiss.index")
    )

    with open(os.path.join(VECTOR_DB, "chunks.pkl"), "wb") as f:
        pickle.dump(chunks, f)

    print("\nVector Database Created Successfully!")
    print(f"Vectors Stored : {index.ntotal}")


def retrieve(question, k=3):
    """
    Search the FAISS index and return the most relevant text chunks.
    """

    index = faiss.read_index(os.path.join(VECTOR_DB, "faiss.index"))

    with open(os.path.join(VECTOR_DB, "chunks.pkl"), "rb") as f:
        chunks = pickle.load(f)

    question_embedding = embedding_model.encode([question]).astype("float32")

    distances, indices = index.search(question_embedding, k)

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results


if __name__ == "__main__":
    build_vector_db()