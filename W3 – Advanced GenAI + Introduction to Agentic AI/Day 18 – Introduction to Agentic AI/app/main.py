
from app.agent import run_agent


def main():

    print("\n===== SMART AI AGENT =====")
    print("Ask me to calculate or check weather.")
    print("Type 'exit' to stop.\n")

    while True:

        user_question = input("You: ").strip()

        if user_question.lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        if not user_question:
            print("Please enter a question.")
            continue

        try:
            answer = run_agent(user_question)

            print("\nAgent:", answer)

        except Exception as error:
            print("\nAgent error:", str(error))

        print()


if __name__ == "__main__":
    main()
