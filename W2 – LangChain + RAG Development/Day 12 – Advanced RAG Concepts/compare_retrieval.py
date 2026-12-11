
from retrieval_service import (
    similarity_search,
    mmr_search,
    display_results
)

def main():

    query = input("Enter your question: ").strip()

    if not query:
        print("Please enter a valid question.")
        return

    # Similarity retrieval
    similarity_results = similarity_search(
        query=query,
        k=3
    )

    # MMR retrieval
    mmr_results = mmr_search(
        query=query,
        k=3,
        fetch_k=10,
        lambda_mult=0.5
    )

    # Display results
    display_results(
        similarity_results,
        "SIMILARITY SEARCH"
    )

    display_results(
        mmr_results,
        "MMR SEARCH"
    )

if __name__ == "__main__":
    main()