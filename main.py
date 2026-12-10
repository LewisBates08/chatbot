from ingestion import load_documents
from embeddings import embed_documents
from retrieval import retrieve
from generation import generate_answer


def main():

    print("Loading company documents...")

    documents = load_documents("documents")

    if not documents:
        print("No company documents found.")
        return

    print("Generating embeddings...")

    documents = embed_documents(documents)

    print(f"Loaded {len(documents)} document chunks.")

    print("\nRadium Knowledge Assistant")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        results = retrieve(
            question,
            documents,
            k=3
        )

        answer = generate_answer(
            question,
            results
        )

        print("\nAssistant:", answer)

        print("\nRetrieved sources:")

        for index, result in enumerate(results, start=1):

            print(
                f"[{index}] {result['source']} "
                f"(chunk {result['chunk_id']}, "
                f"similarity: {result['score']:.3f})"
            )

        print()


if __name__ == "__main__":
    main()