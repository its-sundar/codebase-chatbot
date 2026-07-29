from code_loader import load_code
from vector_store import create_vector_store
from chatbot import ask_question

print("Loading project...")

documents = load_code(".")
vector_store = create_vector_store(documents)

print("Chatbot is ready!")

while True:
    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = ask_question(vector_store, question)

    print("\nAnswer:\n")
    print(answer)