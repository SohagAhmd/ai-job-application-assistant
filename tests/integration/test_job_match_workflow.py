
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from src.workflows.job_match_workflow import match_resume_to_job


class FakeResult:
    def model_dump_json(self, indent=None):
        return '{"data": "test"}'


@pytest.mark.asyncio
async def test_match_resume_to_job_success(monkeypatch):
    resume_result = FakeResult()
    job_description_result = FakeResult()
    expected_result = {"match_score": 90}

    analyze_resume_mock = AsyncMock(return_value=resume_result)
    analyze_job_mock = AsyncMock(return_value=job_description_result)
    job_match_mock = AsyncMock(return_value=expected_result)

    monkeypatch.setattr(
        "src.workflows.job_match_workflow.analyze_resume",
        analyze_resume_mock,
    )
    monkeypatch.setattr(
        "src.workflows.job_match_workflow.analyze_job_description",
        analyze_job_mock,
    )
    monkeypatch.setattr(
        "src.workflows.job_match_workflow.job_match_chain",
        SimpleNamespace(ainvoke=job_match_mock),
    )

    result = await match_resume_to_job(
        "Sample resume",
        "Sample job description",
    )

    assert result == expected_result
    analyze_resume_mock.assert_awaited_once_with("Sample resume")
    analyze_job_mock.assert_awaited_once_with("Sample job description")
    job_match_mock.assert_awaited_once()
