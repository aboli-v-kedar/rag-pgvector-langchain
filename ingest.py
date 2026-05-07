from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def chunk_text(text, size = 500):
    return [text[i:i+size] for i in range(0, len(text), size)]

def store_embeddings(pdf_path):
    conn = get_connection()
    cur = conn.cursor()

    text = extract_text(pdf_path)
    chunks = chunk_text(text)

    for chunk in chunks:
        embedding = model.encode(chunk).tolist() 
        cur.execute(
                    "INSERT INTO documents (content, embedding) VALUES (%s, %s)",
            (chunk, embedding)
                    ) 
        
    conn.commit() 
    cur.close()
    conn.close() 

if __name__ == "__main__":
    store_embeddings("sample.pdf")