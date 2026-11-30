# List comprehension 

numbers = [1, 2, 3, 4, 5]

# squares = []

# for number in numbers:
#     squares.append(number ** 2)

# print(squares)

# Comprehension:

squares = [number ** 2 for number in numbers]
print(squares)


# Dictionary comprehension 
# documents = [
#     "Python",
#     "LangChain",
#     "RAG"
# ]

# document_length = {
#     doc: len(doc)
#     for doc in documents
# }

# print(document_length)


# AI development application: 
documents = [
    {"id": 1, "content": "Python is a programming language"},
    {"id": 2, "content": "LangChain helps build LLM applications"},
    {"id": 3, "content": "RAG combines retrieval and generation"}
]

processed_documents = [
    doc["content"].lower()
    for doc in documents
    if doc["content"]
]
print(processed_documents)