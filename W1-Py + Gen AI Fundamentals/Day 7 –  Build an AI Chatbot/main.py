from chat_service import ChatService

from exceptions import (
    ChatbotError,
    AuthenticationError,
    RateLimitError,
    ConnectionError,
    ResponseError
)


def print_welcome():

    print("\n================================")
    print("       PYTHON AI CHATBOT")
    print("================================")

    print("Type 'exit' to quit.")
    print("Type 'clear' to clear conversation history.")


def main():

    chat_service = None

    try:

        chat_service = ChatService()

        print_welcome()

        print(
            f"\nProvider: {chat_service.config['provider']}"
        )

        print(
            f"Model: {chat_service.model}"
        )

        while True:

            user_prompt = input("\nYou: ").strip()

            if user_prompt.lower() == "exit":

                print("\nChatbot: Goodbye!")
                break

            if user_prompt.lower() == "clear":

                chat_service.clear_history()

                print("\nChatbot: Conversation history cleared.")
                continue

            if not user_prompt:

                print("Chatbot: Please enter a message.")
                continue

            try:

                response = chat_service.generate_response(
                    user_prompt
                )

                print("\nAssistant:", response)

            except AuthenticationError as error:

                print("Authentication error:", error)
                break

            except RateLimitError as error:

                print("Rate limit error:", error)

            except ConnectionError as error:

                print("Connection error:", error)

            except ResponseError as error:

                print("Response error:", error)

            except ChatbotError as error:

                print("Chatbot error:", error)

            except ValueError as error:

                print("Input error:", error)

    except (ValueError, ChatbotError) as error:

        print("Application error:", error)

    except KeyboardInterrupt:

        print("\n\nChatbot stopped by user.")

    finally:

        if chat_service is not None:
            chat_service.close()


if __name__ == "__main__":
    main()