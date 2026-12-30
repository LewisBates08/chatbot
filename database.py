import psycopg
import json 
from embeddings import EMBEDDING_MODEL
def get_connection():

    return psycopg.connect(
        host="localhost",
        port=5433,
        dbname="radium_knowledge",
        user="postgres",
        password='local_dev_password'
    )

def save_documents(documents):

    with get_connection() as conn:

        with conn.cursor() as cursor:

            for document in documents:

                cursor.execute(
                    """
                    INSERT INTO knowledge_chunks
                        (source, chunk_no, content,model, embedding)

                    VALUES (%s, %s, %s, %s, %s::vector)

                    ON CONFLICT (source, chunk_no)

                    DO UPDATE SET
                        content = EXCLUDED.content,
                        model = EXCLUDED.model,
                        embedding = EXCLUDED.embedding

                    """,

                    (
                        document["source"],
                        document["chunk_id"]+1,
                        document["text"],
                        EMBEDDING_MODEL,
                        json.dumps(list(document["embedding"]))
                    )
                )


if __name__ == "__main__":

    from ingestion import load_documents
    from embeddings import embed_documents

    print("Loading documents...")

    documents = load_documents("documents")

    print("Generating embeddings...")

    documents = embed_documents(documents)

    print("Storing documents...")

    save_documents(documents)

    print(f"Successfully stored {len(documents)} chunks.")