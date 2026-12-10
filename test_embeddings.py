import ollama
import numpy as np


def get_embedding(text):
    response = ollama.embed(
        model="embeddinggemma",
        input=text
    )

    return response.embeddings[0]


def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


sentence_a = "We recruit financial advisors."
sentence_b = "We find candidates for wealth management firms."
sentence_c = "I enjoy cooking pasta."

embedding_a = get_embedding(sentence_a)
embedding_b = get_embedding(sentence_b)
embedding_c = get_embedding(sentence_c)

print("A and B:", cosine_similarity(embedding_a, embedding_b))
print("A and C:", cosine_similarity(embedding_a, embedding_c))