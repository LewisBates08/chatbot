import json

from database import get_connection
from embeddings import get_embedding, EMBEDDING_MODEL

def retrieve(question, k=3,threshold=0.35):

    question_embedding = get_embedding(question)
    with get_connection() as conn:

        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    source,
                    chunk_no,
                    content,
                    embedding <=> %s::vector AS distance

                FROM knowledge_chunks

                WHERE model = %s

                ORDER BY distance ASC

                LIMIT %s
                """,
                (
                    json.dumps(list(question_embedding)),
                    EMBEDDING_MODEL,
                    k
                )
            )

            rows = cursor.fetchall()
        results = []

    for row in rows:

        similarity = 1 - row[3]

        if similarity >= threshold:

            results.append({
                "source": row[0],
                "chunk_id": row[1] - 1,
                "text": row[2],
                "score": similarity
            })

    return results


