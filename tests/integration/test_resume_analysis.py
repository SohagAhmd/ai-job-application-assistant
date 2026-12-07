
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from src.workflows.resume_batch_workflow import screen_resumes_for_job


class FakeResult:
    def __init__(self, data):
        self.data = data

    def model_dump_json(self, indent=None):
        return str(self.data)


@pytest.mark.asyncio
async def test_screen_resumes_for_job_success(monkeypatch):
    resume_results = {
        "successful": [
            {"index": 0, "result": FakeResult("Resume 1")},
            {"index": 1, "result": FakeResult("Resume 2")},
        ],
        "failed": [],
    }

    job_description_result = FakeResult("Job description")

    analyze_resumes_mock = AsyncMock(return_value=resume_results)
    analyze_job_mock = AsyncMock(return_value=job_description_result)

    match_batch_mock = AsyncMock(
        return_value=["Match result 1", "Match result 2"]
    )

    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.analyze_resumes",
        analyze_resumes_mock,
    )
    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.analyze_job_description",
        analyze_job_mock,
    )
    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.job_match_chain",
        SimpleNamespace(abatch=match_batch_mock),
    )

    result = await screen_resumes_for_job(
        ["Resume 1", "Resume 2"],
        "Job description",
    )

    assert len(result["successful"]) == 2
    assert result["failed"] == []

    assert result["successful"][0]["index"] == 0
    assert result["successful"][0]["result"] == "Match result 1"

    assert result["successful"][1]["index"] == 1
    assert result["successful"][1]["result"] == "Match result 2"

    match_batch_mock.assert_awaited_once()


@pytest.mark.asyncio
async def test_screen_resumes_for_job_handles_match_failures(monkeypatch):
    resume_results = {
        "successful": [
            {"index": 0, "result": FakeResult("Resume 1")},
            {"index": 1, "result": FakeResult("Resume 2")},
        ],
        "failed": [
            {
                "index": 2,
                "error": ValueError("Resume analysis failed"),
            }
        ],
    }

    job_description_result = FakeResult("Job description")

    match_results = [
        "Match result 1",
        ValueError("Matching failed"),
    ]

    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.analyze_resumes",
        AsyncMock(return_value=resume_results),
    )
    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.analyze_job_description",
        AsyncMock(return_value=job_description_result),
    )
    monkeypatch.setattr(
        "src.workflows.resume_batch_workflow.job_match_chain",
        SimpleNamespace(abatch=AsyncMock(return_value=match_results)),
    )

    result = await screen_resumes_for_job(
        ["Resume 1", "Resume 2", "Resume 3"],
        "Job description",
    )

    assert len(result["successful"]) == 1
    assert len(result["failed"]) == 2

    assert result["successful"][0]["index"] == 0
    assert result["failed"][0]["index"] == 2
    assert result["failed"][1]["index"] == 1

    assert isinstance(result["failed"][1]["error"], ValueError)
