from pathlib import Path


def chunk_text(text, chunk_size=50, overlap=10):

    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):

        chunk = words[i:i + chunk_size]

        chunks.append(" ".join(chunk))

        if i + chunk_size >= len(words):
            break

    return chunks

def load_documents(folder):

    documents = []

    for path in sorted(Path(folder).glob("*.txt")):

        text = path.read_text(encoding="utf-8")

        if not text.strip():
            continue

        chunks = chunk_text(text)

        for index, chunk in enumerate(chunks):

            documents.append({
                "source": path.name,
                "chunk_id": index,
                "text": chunk
            })

    return documents
if __name__ == "__main__":

    documents = load_documents("documents")

    for document in documents:
        print(document)