import gradio as gr
from src.rag_chain import ask


def chatbot(message, history):
    return ask(message)


demo = gr.ChatInterface(
    fn=chatbot,
    title="🤖 Offline RAG Chatbot",
    description="Ask questions from your PDF using Phi-3 running locally."
)

if __name__ == "__main__":
    demo.launch()
