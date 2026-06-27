from sentence_transformers import SentenceTransformer

from src.ingest import load_pdf
from src.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL,
)


def split_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks


def create_embeddings():

    print("Loading embedding model...\n")

    model = SentenceTransformer(EMBEDDING_MODEL)

    text = load_pdf()

    chunks = split_text(text)

    print(f"Creating embeddings for {len(chunks)} chunks...\n")

    embeddings = model.encode(chunks)

    return chunks, embeddings


if __name__ == "__main__":

    chunks, embeddings = create_embeddings()

    print("=" * 60)

    print("Embedding Shape:")

    print(embeddings.shape)

    print("=" * 60)

    print("\nFirst Chunk:\n")

    print(chunks[0][:300])