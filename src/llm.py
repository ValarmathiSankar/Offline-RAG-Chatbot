import requests

URL = "http://127.0.0.1:8080/v1/chat/completions"


def generate_answer(context, question):

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant.\n"
                "Answer ONLY using the provided context.\n"
                "If the answer is not found in the context, reply exactly:\n"
                "'I couldn't find that information in the context.'"
            )
        },
        {
            "role": "user",
            "content": f"""
Context:
{context}

Question:
{question}
"""
        }
    ]

    payload = {
        "model": "phi3",
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 200
    }

    response = requests.post(URL, json=payload)
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"].strip()


if __name__ == "__main__":

    context = """
Python is a programming language.
It is widely used in Artificial Intelligence.
"""

    question = "What is Python?"

    print(generate_answer(context, question))