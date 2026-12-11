
from rag_pipeline import ask_question


def main():

    print("=" * 50)
    print("       PDF RAG QUESTION ANSWERING CHATBOT")
    print("=" * 50)

    print("Ask questions about your uploaded PDF.")
    print("Type 'exit' to stop.")

    while True:

        query = input("\nYou: ").strip()

        if query.lower() == "exit":
            print("Chatbot stopped.")
            break

        if not query:
            print("Please enter a valid question.")
            continue

        try:

            print("\nSearching documents...")

            result = ask_question(
                query=query,
                k=3
            )

            print("\nAI Answer:")
            print(result["answer"])

            print("\nSources:")

            for source in result["sources"]:
                print(
                    f"- {source['file']} "
                    f"(Page: {source['page']})"
                )

            print("-" * 50)

        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
