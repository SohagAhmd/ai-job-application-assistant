from typing import Literal

from pydantic import BaseModel, Field


class SkillGap(BaseModel):
    skill: str
    priority: Literal["high", "medium", "low"]
    reason: str
    learning_recommendation: str


class JobMatchResult(BaseModel):
    match_score: float = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    experience_match: bool
    education_match: bool | None = None
    strengths: list[str]
    weaknesses: list[str]
    skill_gaps: list[SkillGap]
    overall_assessment: str
    recommendation: str