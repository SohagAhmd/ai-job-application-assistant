from pydantic import BaseModel


class JobDescriptionInfo(BaseModel):
    job_title: str
    company_name: str | None = None
    required_skills: list[str]
    preferred_skills: list[str]
    required_experience: str | None = None
    education_requirements: list[str]
    responsibilities: list[str]
    summary: str