import streamlit as st

st.title("🤖 RAG Chatbot - Test")
st.write("If you see this, Streamlit is working!")

# Test database connection
try:
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1")
    cur.close()
    conn.close()
    st.success("✅ Database connection OK")
except Exception as e:
    st.error(f"❌ Database error: {e}")
