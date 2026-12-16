
from langchain_community.vectorstores import Chroma

from app.config import (
    embeddings,
    CHROMA_PATH,
    COLLECTION_NAME
)


def get_vectorstore():

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME
    )

    return vectorstore


def retrieve_documents(question, k=5):

    vectorstore = get_vectorstore()

    documents = vectorstore.similarity_search(
        question,
        k=k
    )

    return documents
