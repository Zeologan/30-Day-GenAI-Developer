# Basic exception handling 

try:
    response = 10 / 0

except ZeroDivisionError as error:
    print(f"Error: {error}")

finally:
    print("Execution completed")




# Custom exceptions 

class LLMAPIError(Exception):
    pass


def call_llm(api_key):

    if not api_key:
        raise LLMAPIError("API key is missing")

    return "LLM response generated"


try:
    result = call_llm("")

except LLMAPIError as error:
    print(error)