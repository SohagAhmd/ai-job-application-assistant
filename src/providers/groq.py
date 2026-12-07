
import re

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


def extract_retry_after(error: GroqRateLimitError) -> float | None:
    response = getattr(error, "response", None)

    if response is not None:
        retry_after = response.headers.get("retry-after")

        if retry_after is not None:
            try:
                return float(retry_after)
            except (TypeError, ValueError):
                pass

    match = re.search(
        r"try again in (\d+(?:\.\d+)?)s",
        str(error),
        re.IGNORECASE,
    )

    if match:
        return float(match.group(1))

    return None


def normalize_groq_error(error: Exception) -> Exception:
    if isinstance(error, GroqRateLimitError):
        return LLMRateLimitError(
            str(error),
            retry_after=extract_retry_after(error),
        )

    if isinstance(error, GroqInternalServerError):
        return LLMServerError(str(error))

    if isinstance(error, GroqAPITimeoutError):
        return LLMTimeoutError(str(error))

    if isinstance(error, GroqAPIConnectionError):
        return LLMConnectionError(str(error))

    return error
