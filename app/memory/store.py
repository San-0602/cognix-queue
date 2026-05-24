import cohere
import os
from dotenv import load_dotenv
from sqlalchemy import text
from app.database import SessionLocal

load_dotenv()

co = cohere.ClientV2(os.getenv("COHERE_API_KEY"))

def store_memory(task_id: str, task_type: str, category: str, 
                  importance_score: int, input_text: str, output_text: str):
    
    embed_response = co.embed(
        texts=[output_text],
        model="embed-english-v3.0",
        input_type="search_document",
        embedding_types=["float"]
    )
    
    embedding = embed_response.embeddings.float[0]
    embedding_str = "[" + ",".join(str(x) for x in embedding) + "]"

    db = SessionLocal()
    try:
        db.execute(text("""
            INSERT INTO memories 
            (task_id, task_type, category, importance_score, input_text, output_text, embedding)
            VALUES (:task_id, :task_type, :category, :importance_score, :input_text, :output_text, :embedding)
        """), {
            "task_id": task_id,
            "task_type": task_type,
            "category": category,
            "importance_score": importance_score,
            "input_text": input_text,
            "output_text": output_text,
            "embedding": embedding_str
        })
        db.commit()
        print(f"Memory stored for task {task_id}")
    finally:
        db.close()


def search_memory(query: str, limit: int = 5) -> list:
    
    embed_response = co.embed(
        texts=[query],
        model="embed-english-v3.0",
        input_type="search_query",
        embedding_types=["float"]
    )
    
    query_embedding = embed_response.embeddings.float[0]
    embedding_str = "[" + ",".join(str(x) for x in query_embedding) + "]"

    db = SessionLocal()
    try:
        results = db.execute(text("""
            SELECT task_id, task_type, category, importance_score, 
                   input_text, output_text,
                   1 - (embedding <=> :embedding) as similarity
            FROM memories
            ORDER BY embedding <=> :embedding
            LIMIT :limit
        """), {
            "embedding": embedding_str,
            "limit": limit
        })
        
        rows = results.fetchall()
        return [
            {
                "task_id": row[0],
                "task_type": row[1],
                "category": row[2],
                "importance_score": row[3],
                "input_text": row[4],
                "output_text": row[5],
                "similarity": round(row[6], 3)
            }
            for row in rows
        ]
    finally:
        db.close()