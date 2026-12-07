
import httpx

from groq import (
    APIConnectionError as GroqAPIConnectionError,
    APITimeoutError as GroqAPITimeoutError,
    InternalServerError as GroqInternalServerError,
    RateLimitError as GroqRateLimitError,
)

from src.config.llm_errors import (
    LLMConnectionError,
    LLMRateLimitError,
    LLMServerError,
    LLMTimeoutError,
)
from src.providers.groq import (
    extract_retry_after,
    normalize_groq_error,
)


def create_response(status_code=429, headers=None):
    request = httpx.Request("POST", "https://api.groq.com")
    return httpx.Response(
        status_code,
        request=request,
        headers=headers or {},
    )


def test_normalize_rate_limit_error():
    error = GroqRateLimitError(
        "Rate limit reached. Please try again in 5s.",
        response=create_response(),
        body=None,
    )

    result = normalize_groq_error(error)

    assert isinstance(result, LLMRateLimitError)
    assert result.retry_after == 5


def test_normalize_server_error():
    error = GroqInternalServerError(
        "Internal server error",
        response=create_response(500),
        body=None,
    )

    result = normalize_groq_error(error)

    assert isinstance(result, LLMServerError)


def test_normalize_timeout_error():
    request = httpx.Request("POST", "https://api.groq.com")
    error = GroqAPITimeoutError(request=request)

    result = normalize_groq_error(error)

    assert isinstance(result, LLMTimeoutError)


def test_normalize_connection_error():
    request = httpx.Request("POST", "https://api.groq.com")
    error = GroqAPIConnectionError(
        message="Connection failed",
        request=request,
    )

    result = normalize_groq_error(error)

    assert isinstance(result, LLMConnectionError)


def test_unknown_error_remains_unchanged():
    error = ValueError("Unknown error")

    result = normalize_groq_error(error)

    assert result is error


def test_extract_retry_after_from_header():
    response = create_response(
        headers={"retry-after": "12"}
    )

    error = GroqRateLimitError(
        "Rate limit reached",
        response=response,
        body=None,
    )

    assert extract_retry_after(error) == 12


def test_extract_retry_after_from_message():
    error = GroqRateLimitError(
        "Please try again in 2.5s.",
        response=create_response(),
        body=None,
    )

    assert extract_retry_after(error) == 2.5


def test_extract_retry_after_when_unavailable():
    error = GroqRateLimitError(
        "Rate limit reached",
        response=create_response(),
        body=None,
    )

    assert extract_retry_after(error) is None
