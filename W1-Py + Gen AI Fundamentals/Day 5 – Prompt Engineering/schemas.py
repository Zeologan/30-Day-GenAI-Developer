from pydantic import BaseModel, Field

class ResumeAnalysis(BaseModel):

    candidate_name: str

    email: str | None = None

    skills: list[str] = Field(default_factory=list)

    experience_years: float = Field(default=0, ge=0)

    previous_roles: list[str] = Field(default_factory=list)