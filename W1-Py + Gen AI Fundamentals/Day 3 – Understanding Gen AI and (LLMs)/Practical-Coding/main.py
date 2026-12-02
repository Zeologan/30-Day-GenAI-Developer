from tokenizer import tokenize_text
from token_counter import calculate_tokens


def main():

    prompt = """
    Explain Generative AI,
    Large Language Models,
    Transformers and RAG.
    """

    result = tokenize_text(prompt)

    print("\nTOKENIZATION RESULT")

    print("Text:", result["original_text"])

    print("Tokens:", result["tokens"])

    print("Token IDs:", result["token_ids"])

    print("Total tokens:", result["total_tokens"])

    print("\nTOKEN COUNT")

    print(calculate_tokens(prompt))


if __name__ == "__main__":
    main()