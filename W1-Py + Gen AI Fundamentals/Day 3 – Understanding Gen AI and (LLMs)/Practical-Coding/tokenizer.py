import tiktoken


def tokenize_text(text: str):

    encoding = tiktoken.get_encoding("cl100k_base")

    tokens = encoding.encode(text)

    decoded_tokens = [
        encoding.decode([token])
        for token in tokens
    ]

    return {
        "original_text": text,
        "tokens": decoded_tokens,
        "token_ids": tokens,
        "total_tokens": len(tokens)
    }


if __name__ == "__main__":

    text = "I am learning Generative AI with Python."

    result = tokenize_text(text)

    print("Original:", result["original_text"])
    print("Tokens:", result["tokens"])
    print("Token IDs:", result["token_ids"])
    print("Total tokens:", result["total_tokens"])