# db/repository.py
import psycopg2

def insert_chunk(conn, chunk, embedding):
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO documents (book_id, chapter, section, page, content, embedding)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        "book1",
        chunk["chapter"],
        chunk["section"],
        chunk["page"],
        chunk["content"],
        embedding
    ))

    conn.commit()   