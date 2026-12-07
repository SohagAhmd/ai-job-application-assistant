
import asyncio

import pytest
from langchain_core.runnables import RunnableLambda

from src.config.llm_errors import (
    LLMConnectionError,
    LLMRateLimitError,
    LLMServerError,
    LLMTimeoutError,
)
from src.config.reliability import (
    apply_retry,
    apply_timeout,
)


@pytest.mark.asyncio
async def test_retry_succeeds_after_temporary_error(monkeypatch):
    attempts = 0

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1

        if attempts == 1:
            raise LLMConnectionError("Temporary connection error")

        return "success"

    async def fake_sleep(seconds):
        pass

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))
    result = await runnable.ainvoke({})

    assert result == "success"
    assert attempts == 2


@pytest.mark.asyncio
async def test_retry_stops_after_max_retries(monkeypatch):
    attempts = 0

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1
        raise LLMServerError("Server unavailable")

    async def fake_sleep(seconds):
        pass

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))

    with pytest.raises(LLMServerError):
        await runnable.ainvoke({})

    assert attempts == 4


@pytest.mark.asyncio
async def test_retry_does_not_retry_non_retryable_error(monkeypatch):
    attempts = 0

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1
        raise ValueError("Invalid input")

    async def fake_sleep(seconds):
        pass

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))

    with pytest.raises(ValueError):
        await runnable.ainvoke({})

    assert attempts == 1


@pytest.mark.asyncio
async def test_retry_rejects_excessive_retry_after(monkeypatch):
    attempts = 0

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1
        raise LLMRateLimitError(
            "Rate limit reached",
            retry_after=3600,
        )

    async def fake_sleep(seconds):
        pytest.fail("Sleep should not be called")

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))

    with pytest.raises(LLMRateLimitError):
        await runnable.ainvoke({})

    assert attempts == 1


@pytest.mark.asyncio
async def test_retry_accepts_retry_after_within_limit(monkeypatch):
    attempts = 0
    sleep_times = []

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1

        if attempts == 1:
            raise LLMRateLimitError(
                "Rate limit reached",
                retry_after=5,
            )

        return "success"

    async def fake_sleep(seconds):
        sleep_times.append(seconds)

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))
    result = await runnable.ainvoke({})

    assert result == "success"
    assert attempts == 2
    assert sleep_times == [5]


@pytest.mark.asyncio
async def test_retry_rejects_negative_retry_after(monkeypatch):
    attempts = 0

    async def fake_llm(input_data):
        nonlocal attempts
        attempts += 1
        raise LLMRateLimitError(
            "Invalid retry-after",
            retry_after=-5,
        )

    async def fake_sleep(seconds):
        pytest.fail("Sleep should not be called")

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    runnable = apply_retry(RunnableLambda(fake_llm))

    with pytest.raises(LLMRateLimitError):
        await runnable.ainvoke({})

    assert attempts == 1


@pytest.mark.asyncio
async def test_timeout_raises_llm_timeout_error(monkeypatch):
    async def slow_llm(input_data):
        await asyncio.sleep(1)

    monkeypatch.setattr(
        "src.config.reliability.REQUEST_TIMEOUT",
        0.01,
    )

    runnable = apply_timeout(RunnableLambda(slow_llm))

    with pytest.raises(LLMTimeoutError):
        await runnable.ainvoke({})
