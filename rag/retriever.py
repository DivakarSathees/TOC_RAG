# rag/retriever.py

def retrieve(conn, query_embedding, chapter=None):
    cur = conn.cursor()

    if chapter:
        cur.execute("""
            SELECT content, chapter, section, page
            FROM documents
            WHERE chapter = %s
            ORDER BY embedding <-> %s
            LIMIT 5
        """, (chapter, query_embedding))
    else:
        cur.execute("""
            SELECT content, chapter, section, page
            FROM documents
            ORDER BY embedding <-> %s
            LIMIT 5
        """, (query_embedding,))

    return cur.fetchall()