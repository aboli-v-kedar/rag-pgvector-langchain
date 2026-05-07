from sentence_transformers import SentenceTransformer
from db import get_connection
from transformers import pipeline
import numpy as np
import json

model = SentenceTransformer("all-MiniLM-L6-v2")

llm = pipeline("text-generation", model="google/flan-t5-base")

def cosine_similarity(a, b):
    # Ensure both are numpy arrays
    a = np.array(a) if not isinstance(a, np.ndarray) else a
    b = np.array(b) if not isinstance(b, np.ndarray) else b
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def get_answer(query):
    conn = get_connection()
    cur = conn.cursor()

    query_embedding = model.encode(query)

    cur.execute("SELECT content, embedding FROM documents")
    rows = cur.fetchall()

    scored = []
    for content, embedding in rows:
        # Convert embedding from string or list to numpy array
        if isinstance(embedding, str):
            try:
                embedding = json.loads(embedding)
            except:
                embedding = [float(x) for x in embedding.strip('[]').split(',')]
        
        sim = cosine_similarity(query_embedding, embedding)
        scored.append((sim, content))

    scored.sort(reverse=True)
    top_chunks = [c for _, c in scored[:3]]

    context = " ".join(top_chunks)

    response = llm(
        f"Answer based on context: {context} Question: {query}",
        max_new_tokens=256,
        do_sample=False
    )

    return response[0]["generated_text"]