import numpy as np

from sentence_transformers import SentenceTransformer

# 1. Load the embedding model

def load_embedding_model():

    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    return model

# 2. Sample sentences

def get_sample_sentences():

    sentences = [
        "Python is a popular programming language.",
        "Django is a Python framework for web development.",
        "FastAPI is used to build high-performance APIs.",
        "Machine learning helps computers learn from data.",
        "Deep learning uses neural networks.",
        "React is a JavaScript library for frontend development.",
        "Angular is a TypeScript framework for web applications.",
        "Vector databases store numerical embeddings.",
        "RAG combines information retrieval with language models.",
        "Cosine similarity measures the similarity between vectors."
    ]

    return sentences

# 3. Generate embeddings

def generate_embeddings(model, sentences):

    embeddings = model.encode(
        sentences,
        convert_to_numpy=True
    )

    return embeddings

# 4. Calculate cosine similarity

def calculate_cosine_similarity(vector_a, vector_b):

    dot_product = np.dot(vector_a, vector_b)

    magnitude_a = np.linalg.norm(vector_a)

    magnitude_b = np.linalg.norm(vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    similarity = dot_product / (
        magnitude_a * magnitude_b
    )

    return float(similarity)

# 5. Search for relevant sentences

def semantic_search(
    model,
    query,
    sentences,
    sentence_embeddings,
    top_k=3
):

    # Convert query into an embedding

    query_embedding = model.encode(
        query,
        convert_to_numpy=True
    )

    results = []

    # Compare query with every sentence

    for index, sentence_embedding in enumerate(
        sentence_embeddings
    ):

        score = calculate_cosine_similarity(
            query_embedding,
            sentence_embedding
        )

        results.append({
            "sentence": sentences[index],
            "similarity": score
        })

    # Sort by highest similarity

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]

# 6. Main application

def main():

    print("Loading embedding model...")

    model = load_embedding_model()

    sentences = get_sample_sentences()

    print("\nGenerating sentence embeddings...")

    sentence_embeddings = generate_embeddings(
        model,
        sentences
    )

    print("Embeddings generated successfully!")

    print("\nEmbedding shape:", sentence_embeddings.shape)

    print("\nAvailable sentences:")

    for index, sentence in enumerate(sentences, start=1):

        print(f"{index}. {sentence}")

    while True:

        print("\nEnter your search query.")

        query = input("Query: ")

        if query.lower() == "exit":
            break

        results = semantic_search(
            model,
            query,
            sentences,
            sentence_embeddings,
            top_k=3
        )

        print("\n--- Semantic Search Results ---")

        for index, result in enumerate(results, start=1):

            print(f"\nRank: {index}")

            print("Sentence:", result["sentence"])

            print(
                "Similarity:",
                round(result["similarity"], 4)
            )

if __name__ == "__main__":
    main()