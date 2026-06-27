import os
import pickle
import faiss

from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_MODEL, VECTOR_DB


class Retriever:

    def __init__(self):

        print("Loading FAISS index...")

        self.model = SentenceTransformer(EMBEDDING_MODEL)

        self.index = faiss.read_index(
            os.path.join(VECTOR_DB, "faiss.index")
        )

        with open(os.path.join(VECTOR_DB, "chunks.pkl"), "rb") as f:
            self.chunks = pickle.load(f)

    def search(self, query, top_k=3):

        query_embedding = self.model.encode([query]).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        results = []

        for idx in indices[0]:
            results.append(self.chunks[idx])

        return results


if __name__ == "__main__":

    retriever = Retriever()

    question = input("Ask a question: ")

    results = retriever.search(question)

    print("\nTop Results\n")

    print("=" * 70)

    for i, chunk in enumerate(results, 1):
        print(f"\nResult {i}\n")
        print(chunk)
        print("=" * 70)