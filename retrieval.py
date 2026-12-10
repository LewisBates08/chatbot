import numpy as np

from embeddings import get_embedding


def cosine_similarity(a, b):

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def retrieve(question, documents, k=3):

    question_embedding = get_embedding(question)

    results = []

    for document in documents:

        score = cosine_similarity(
            question_embedding,
            document["embedding"]
        )

        results.append({
            "source": document["source"],
            "chunk_id": document["chunk_id"],
            "text": document["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:k]

if __name__ == "__main__":

    from ingestion import load_documents
    from embeddings import embed_documents

    documents = load_documents("documents")

    documents = embed_documents(documents)

    question = "How many candidates should be in a market map?"

    results = retrieve(question, documents)

    for result in results:

        print("Source:", result["source"])
        print("Score:", result["score"])
        print("Text:", result["text"])
        print()