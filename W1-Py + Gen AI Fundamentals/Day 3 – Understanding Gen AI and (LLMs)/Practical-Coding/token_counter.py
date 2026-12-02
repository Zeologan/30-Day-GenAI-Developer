import tiktoken


def calculate_tokens(text: str) -> int:

    encoding = tiktoken.get_encoding("cl100k_base")

    return len(encoding.encode(text))


prompts = [

    "Hello",

    "Explain artificial intelligence",

    "Explain Generative AI and Large Language Models",

    "Explain how RAG works using Python and LangChain"

]


for prompt in prompts:

    count = calculate_tokens(prompt)

    print("-" * 50)

    print("Prompt:", prompt)

    print("Token count:", count)