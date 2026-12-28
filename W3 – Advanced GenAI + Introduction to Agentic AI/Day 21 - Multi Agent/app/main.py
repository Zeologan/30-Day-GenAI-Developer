from pathlib import Path
from datetime import datetime

from app.workflow import build_workflow


REPORTS_DIR = Path("reports")


def save_report(topic, report):

    REPORTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    filename = (
        datetime.now().strftime("%Y%m%d_%H%M%S")
        + "_research_report.md"
    )

    filepath = REPORTS_DIR / filename

    content = f"""
# Research Report

**Topic:** {topic}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

{report}
"""

    filepath.write_text(
        content,
        encoding="utf-8"
    )

    return filepath


def run_research(topic):

    workflow = build_workflow()

    initial_state = {
        "topic": topic,
        "research_output": "",
        "final_report": ""
    }

    print("\nStarting Multi-Agent Research System")

    result = workflow.invoke(initial_state)

    research_output = result["research_output"]

    final_report = result["final_report"]

    print("\nResearch completed.")

    print("\nFinal Report:")
    print("=" * 60)

    print(final_report)

    filepath = save_report(
        topic,
        final_report
    )

    print("\nReport saved successfully:")
    print(filepath)

    return result


def main():

    print("MULTI-AGENT RESEARCH SYSTEM")

    print("=" * 40)

    topic = input(
        "\nEnter your research topic: "
    ).strip()

    if not topic:

        print("Please enter a valid topic.")

        return

    try:

        run_research(topic)

    except Exception as error:

        print("\nResearch workflow failed:")
        print(error)


if __name__ == "__main__":
    main()