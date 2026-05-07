import streamlit as st
import sys

st.write("✓ App started")

try:
    st.write("✓ Loading query module...")
    from query import get_answer
    st.write("✓ Query module loaded")
except Exception as e:
    st.error(f"Error loading query: {e}")
    sys.exit(1)

st.title("💬 RAG Chatbot")

query = st.text_input("Ask your question:")

if query:
    with st.spinner("🤔 Thinking..."):
        try:
            answer = get_answer(query)
            st.write("🤖 **Answer:**")
            st.write(answer)
        except Exception as e:
            st.error(f"Error: {e}")
