from retrieval import retrieve
from generation import generate_answer

def main():

    print("\nRadium Knowledge Assistant")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        results = retrieve(question, k=3)

        if not results:
            print(
        "\nAssistant: I couldn't find enough "
        "information in Radium's knowledge base "
        "to answer that question.\n"
    )
            continue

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