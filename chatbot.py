from langchain_ollama import ChatOllama


def ask_question(vector_store, question):
    llm = ChatOllama(
        model="llama3.1",
        temperature=0
    )

    docs = vector_store.similarity_search(question, k=4)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an AI assistant that answers questions about a codebase.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content