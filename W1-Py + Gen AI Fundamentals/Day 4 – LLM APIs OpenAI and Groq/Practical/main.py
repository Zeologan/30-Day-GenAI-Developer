from llm_service import LLMService

from exceptions import (
    LLMAuthenticationError,
    LLMRateLimitError,
    LLMConnectionError,
    LLMResponseError
)

def main():

    service = None

    try:

        # Initialize Groq provider
        service = LLMService(provider="openai")

        while True:

            prompt = input("\nEnter your prompt (exit to quit): ")

            if prompt.lower() == "exit":
                break

            if not prompt.strip():
                print("Please enter a valid prompt.")
                continue

            result = service.generate_response(
                prompt=prompt,
                temperature=0.7
            )

            print("\nAI RESPONSE:")
            print(result["response"])

            print("\nTOKEN USAGE:")
            print(result["usage"])

    except LLMAuthenticationError as error:

        print("Authentication Error:", error)

    except LLMRateLimitError as error:

        print("Rate Limit Error:", error)

    except LLMConnectionError as error:

        print("Connection Error:", error)

    except LLMResponseError as error:

        print("Response Error:", error)

    except ValueError as error:

        print("Configuration Error:", error)

    finally:

        if service:
            service.close()

if __name__ == "__main__":
    main()