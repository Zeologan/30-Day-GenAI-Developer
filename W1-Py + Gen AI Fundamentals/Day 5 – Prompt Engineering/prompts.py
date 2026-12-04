def create_resume_summary_prompt(
    resume_text: str,
    job_role: str
) -> str:

    return f"""
    Analyze the following resume for the role of {job_role}.

    Instructions:
    1. Write a professional summary.
    2. Identify important technical skills.
    3. Highlight relevant work experience.
    4. Mention important projects.
    5. Do not invent information.
    6. If information is missing, mention that it is not specified.

    Keep the summary between 100 and 150 words.

    Resume:
    {resume_text}
    """

def create_job_description_prompt(
    job_title: str,
    skills: list[str],
    experience: str
) -> str:

    skills_text = ", ".join(skills)

    return f"""
    You are an experienced technical recruiter.

    Generate a professional job description.

    Job Title: {job_title}
    Required Skills: {skills_text}
    Experience: {experience}

    Include these sections:
    1. Job Overview
    2. Responsibilities
    3. Required Skills
    4. Preferred Skills
    5. Experience Requirements

    Do not add unsupported company-specific information.
    """

def create_resume_json_prompt(resume_text: str) -> str:

    return f"""
    Extract candidate information from the resume.

    Return a JSON object containing:
    - candidate_name
    - email
    - skills
    - experience_years
    - previous_roles

    Rules:
    - Do not invent information.
    - Use null if the email is unavailable.
    - Use an empty list if skills or roles are unavailable.
    - Use 0 if experience is not specified.
    - Return JSON only.

    Resume:
    {resume_text}
    """