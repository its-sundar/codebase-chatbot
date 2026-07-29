import streamlit as st

from code_loader import load_code
from vector_store import create_vector_store
from chatbot import ask_question

st.set_page_config(page_title="Codebase Chatbot", page_icon="💻")

st.title("💻 Codebase Chatbot")
st.write("Ask questions about your project source code.")

if "vector_store" not in st.session_state:
    with st.spinner("Loading project..."):
        documents = load_code(".")
        st.session_state.vector_store = create_vector_store(documents)

st.success("Project loaded successfully!")

question = st.text_input("Ask a question")

if question:
    with st.spinner("Thinking..."):
        answer = ask_question(st.session_state.vector_store, question)

    st.subheader("Answer")
    st.write(answer)