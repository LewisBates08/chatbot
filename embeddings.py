import ollama

EMBEDDING_MODEL = "embeddinggemma"


def get_embedding(text):

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response.embeddings[0]


def embed_documents(documents):

    for document in documents:

        document["embedding"] = get_embedding(
            document["text"]
        )

    return documents

if __name__ == "__main__":

    from ingestion import load_documents

    documents = load_documents("documents")

    documents = embed_documents(documents)

    for document in documents:

        print("Source:", document["source"])

        print(
            "Dimensions:",
            len(document["embedding"])
        )