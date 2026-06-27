from src.vector_db import retrieve
from src.llm import generate_answer


def ask(question):

    chunks = retrieve(question)

    context = "\n\n".join(chunks)

    answer = generate_answer(context, question)

    return answer


if __name__ == "__main__":

    while True:

        question = input("\nAsk: ")

        if question.lower() == "exit":
            break

        print("\nAnswer:\n")

        print(ask(question))