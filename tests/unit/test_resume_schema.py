
import pytest
from pydantic import ValidationError

from src.schemas.resume import ResumeInfo


def test_resume_info_with_valid_data():
    data = {
        "full_name": "Sohag Miah",
        "email": "sohag@example.com",
        "phone": "+8801610615509",
        "skills": ["Python", "FastAPI", "LangChain"],
        "education": ["BSc in Computer Science"],
        "experience_years": 2.0,
        "work_experience": ["Software Engineer"],
        "summary": "Software Engineer with AI engineering experience.",
    }

    resume = ResumeInfo(**data)

    assert resume.full_name == "Sohag Miah"
    assert resume.email == "sohag@example.com"
    assert resume.experience_years == 2.0
    assert len(resume.skills) == 3


def test_resume_info_with_optional_fields_missing():
    data = {
        "full_name": "Sohag Miah",
        "skills": ["Python"],
        "education": ["BSc in CSE"],
        "work_experience": ["Software Engineer"],
        "summary": "Software Engineer.",
    }

    resume = ResumeInfo(**data)

    assert resume.email is None
    assert resume.phone is None
    assert resume.experience_years is None


def test_resume_info_missing_required_field():
    data = {
        "email": "sohag@example.com",
        "skills": ["Python"],
        "education": ["BSc in CSE"],
        "work_experience": ["Software Engineer"],
        "summary": "Software Engineer.",
    }

    with pytest.raises(ValidationError):
        ResumeInfo(**data)


def test_resume_info_rejects_invalid_skills_type():
    data = {
        "full_name": "Sohag Miah",
        "skills": "Python",
        "education": ["BSc in CSE"],
        "work_experience": ["Software Engineer"],
        "summary": "Software Engineer.",
    }

    with pytest.raises(ValidationError):
        ResumeInfo(**data)


def test_resume_info_model_dump():
    resume = ResumeInfo(
        full_name="Sohag Miah",
        skills=["Python"],
        education=["BSc in CSE"],
        work_experience=["Software Engineer"],
        summary="Software Engineer.",
    )

    result = resume.model_dump()

    assert isinstance(result, dict)
    assert result["full_name"] == "Sohag Miah"
    assert result["skills"] == ["Python"]
