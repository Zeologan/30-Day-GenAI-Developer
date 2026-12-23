
from uuid import uuid4

from app.workflow import workflow
thread_id = str(uuid4())
def run_agent(question: str):

    initial_state = {
        "question": question,
        "route": "",
        "answer": ""
    }

    # Each conversation should have a thread ID.
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = workflow.invoke(
        initial_state,
        config=config
    )

    # saved_state = workflow.get_state(config)
    # print(saved_state.values)
    return result

def main():

    print("\n===== LANGGRAPH AI WORKFLOW =====")
    print(workflow.get_graph().draw_mermaid())
    print("Ask a math or general question.")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            result = run_agent(question)

            print("\nSelected route:", result["route"])

            print("\nAgent:", result["answer"])

        except Exception as error:

            print("\nWorkflow error:", str(error))

        print()



if __name__ == "__main__":
    main()