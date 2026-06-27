1.Project Overview:

Offline RAG Chatbot using Phi-3

2.Features:

Offline document question answering
PDF ingestion
Semantic search using FAISS
Sentence Transformer embeddings
Local Phi-3 inference
Gradio UI

3.Tech Stack:

Python
FAISS
Sentence Transformers
llama.cpp
Phi-3 GGUF
Gradio

4.Architecture:

PDF
 │
 ▼
Text Extraction
 │
 ▼
Chunking
 │
 ▼
Embeddings
 │
 ▼
FAISS Vector Store
 │
 ▼
Retriever
 │
 ▼
Phi-3 (llama.cpp)
 │
 ▼
Answer

5.Installation:

git clone <repo>

cd Offline-RAG-Chatbot

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

6.## Download Model

Download the Phi-3 GGUF model from Hugging Face and place it inside:

models/

Example:

models/Phi-3-mini-4k-instruct-q4.gguf