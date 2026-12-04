from pydantic import BaseModel


class ResumeInfo(BaseModel):
    full_name: str
    email: str | None = None
    phone: str | None = None
    skills: list[str]
    education: list[str]
    experience_years: float | None = None
    work_experience: list[str]
    summary: str