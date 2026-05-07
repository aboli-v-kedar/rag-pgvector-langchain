import streamlit as st
from query import get_answer

st.title("📄 RAG Chatbot (Local)")

query = st.text_input("Ask your question:")

if query:
    answer = get_answer(query)
    st.write("🤖", answer)