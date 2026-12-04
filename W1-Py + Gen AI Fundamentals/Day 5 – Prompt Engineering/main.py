from prompts import (
    create_resume_summary_prompt,
    create_job_description_prompt,
    create_resume_json_prompt
)

from llm_service import generate_text, generate_json

def resume_summarizer():

    print("\n--- Resume Summarizer ---")

    job_role = input("Enter target job role: ")

    print("Paste resume content below.")
    resume_text = input("Resume: ")

    prompt = create_resume_summary_prompt(
        resume_text,
        job_role
    )

    result = generate_text(prompt)

    print("\n--- Resume Summary ---")
    print(result)

def job_description_generator():

    print("\n--- Job Description Generator ---")

    job_title = input("Enter job title: ")

    skills_input = input("Enter skills separated by commas: ")

    skills = [
        skill.strip()
        for skill in skills_input.split(",")
        if skill.strip()
    ]

    experience = input("Enter experience requirement: ")

    prompt = create_job_description_prompt(
        job_title,
        skills,
        experience
    )

    result = generate_text(prompt)

    print("\n--- Generated Job Description ---")
    print(result)

def structured_resume_generator():

    print("\n--- Structured Resume Generator ---")

    resume_text = input("Paste resume content: ")

    prompt = create_resume_json_prompt(resume_text)

    result = generate_json(prompt)

    print("\n--- Structured Resume Data ---")

    print(result.model_dump_json(indent=4))

def main():

    while True:

        print("\n===== DAY 05 PROMPT ENGINEERING =====")

        print("1. Resume Summarizer")
        print("2. Job Description Generator")
        print("3. Structured JSON Generator")
        print("4. Exit")

        choice = input("\nSelect option: ")

        try:

            if choice == "1":
                resume_summarizer()

            elif choice == "2":
                job_description_generator()

            elif choice == "3":
                structured_resume_generator()

            elif choice == "4":
                print("Exiting application...")
                break

            else:
                print("Invalid option. Try again.")

        except Exception as error:
            print(f"Error: {error}")

if __name__ == "__main__":
    main()