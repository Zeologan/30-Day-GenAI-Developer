from document_processor import (
    load_all_documents,
    add_custom_metadata,
    split_documents,
    inspect_chunks
)

def main():

    folder_path = "documents"

    # Step 1: Load documents
    documents = load_all_documents(
        folder_path
    )

    if not documents:

        print("No documents found.")

        return

    # Step 2: Add metadata
    documents = add_custom_metadata(
        documents
    )

    # Step 3: Split documents
    chunks = split_documents(
        documents,
        chunk_size=1000,
        chunk_overlap=200
    )

    # Step 4: Inspect chunks
    inspect_chunks(chunks)

if __name__ == "__main__":

    main()