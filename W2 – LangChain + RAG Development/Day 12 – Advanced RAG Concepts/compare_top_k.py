
from retrieval_service import similarity_search

def main():

    query = input("Enter your question: ").strip()

    if not query:
        print("Please enter a valid question.")
        return

    k_values = [1, 3, 5, 10]

    for k in k_values:

        print(f"\n\n========== TOP K: {k} ==========")

        results = similarity_search(
            query=query,
            k=k
        )

        for index, document in enumerate(results, start=1):

            print(f"\nChunk {index}")
            print(document.page_content[:400])

            print(
                "Source:",
                document.metadata.get("file_name")
            )

if __name__ == "__main__":
    main()