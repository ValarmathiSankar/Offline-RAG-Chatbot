import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PDF_PATH = os.path.join(BASE_DIR, "data", "AI.pdf")

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "Phi-3-mini-4k-instruct-q4.gguf"
)

VECTOR_DB = os.path.join(BASE_DIR, "vectorstore")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 300
CHUNK_OVERLAP = 30

TOP_K = 3