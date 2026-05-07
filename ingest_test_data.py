from sentence_transformers import SentenceTransformer
from db import get_connection

model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample documents for testing
sample_documents = [
    "Python is a high-level programming language known for its simplicity and readability. It was created by Guido van Rossum and first released in 1991.",
    "Machine learning is a subset of artificial intelligence that focuses on the development of algorithms and statistical models that enable computers to learn from and make predictions on data.",
    "Vector databases are specialized databases designed to store and search high-dimensional vectors efficiently. They are commonly used in machine learning and semantic search applications.",
    "Natural language processing (NLP) is a branch of artificial intelligence that helps computers understand, interpret, and generate human language in a meaningful way.",
    "Deep learning is part of machine learning methods based on artificial neural networks with representation learning. It has applications in computer vision, speech recognition, and NLP.",
]

def store_test_data():
    try:
        conn = get_connection()
        cur = conn.cursor()
        
        # Check if table exists, if not create it
        cur.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id SERIAL PRIMARY KEY,
                content TEXT NOT NULL,
                embedding vector
            )
        """)
        
        # Clear existing data
        cur.execute("DELETE FROM documents")
        
        print("Ingesting test data...")
        for i, doc in enumerate(sample_documents, 1):
            embedding = model.encode(doc).tolist()
            cur.execute(
                "INSERT INTO documents (content, embedding) VALUES (%s, %s)",
                (doc, embedding)
            )
            print(f"✓ Inserted document {i}/{len(sample_documents)}")
        
        conn.commit()
        print(f"\n✅ Successfully ingested {len(sample_documents)} documents!")
        
        # Verify data
        cur.execute("SELECT COUNT(*) FROM documents")
        count = cur.fetchone()[0]
        print(f"Total documents in database: {count}")
        
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure PostgreSQL is running and the database 'ragdb' exists.")

if __name__ == "__main__":
    store_test_data()
