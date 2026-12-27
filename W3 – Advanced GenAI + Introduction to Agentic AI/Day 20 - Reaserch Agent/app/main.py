from uuid import uuid4

from langchain_core.messages import HumanMessage, AIMessage
from langgraph.types import Command

from app.agent import build_agent


def print_response(result):

    if "__interrupt__" in result:

        for interrupt_info in result["__interrupt__"]:

            print("\nHUMAN APPROVAL REQUIRED")
            print("-----------------------")
            print(interrupt_info.value)

        return

    messages = result.get("messages", [])

    if messages:

        last_message = messages[-1]

        if isinstance(last_message, AIMessage):
            print("\nAGENT:", last_message.content)


def main():

    agent = build_agent()

    # One ID for this CLI conversation
    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        },
        "recursion_limit": 20
    }

    print("Research Agent Started")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            result = agent.invoke(
                {
                    "messages": [
                        HumanMessage(content=question)
                    ]
                },
                config=config
            )

            # Check whether the agent is waiting
            # for human approval.
            if "__interrupt__" in result:

                print_response(result)

                decision = input(
                    "\nApprove this action? (yes/no): "
                ).strip().lower()

                approved = decision == "yes"

                result = agent.invoke(
                    Command(
                        resume={
                            "approved": approved
                        }
                    ),
                    config=config
                )

            print_response(result)

        except Exception as error:

            print(f"\nAgent error: {error}")


if __name__ == "__main__":
    main()