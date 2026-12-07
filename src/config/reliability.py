
import asyncio
import random
from collections.abc import Callable

from langchain_core.runnables import Runnable, RunnableLambda

from src.config.llm_errors import (
    LLMConnectionError,
    LLMRateLimitError,
    LLMServerError,
    LLMTimeoutError,
)


REQUEST_TIMEOUT = 30

MAX_RETRIES = 3
INITIAL_BACKOFF = 1
MAX_BACKOFF = 8
MAX_RETRY_AFTER = 60
JITTER = True


RETRYABLE_ERRORS = (
    LLMConnectionError,
    LLMTimeoutError,
    LLMRateLimitError,
    LLMServerError,
)


def apply_error_normalization(
    runnable: Runnable,
    normalizer: Callable[[Exception], Exception],
) -> Runnable:
    async def invoke_with_normalization(input_data):
        try:
            return await runnable.ainvoke(input_data)

        except Exception as error:
            normalized_error = normalizer(error)

            if normalized_error is not error:
                raise normalized_error from error

            raise

    return RunnableLambda(invoke_with_normalization)


def apply_retry(runnable: Runnable) -> Runnable:
    async def invoke_with_retry(input_data):
        for attempt in range(MAX_RETRIES + 1):
            try:
                return await runnable.ainvoke(input_data)

            except RETRYABLE_ERRORS as error:
                if attempt == MAX_RETRIES:
                    raise

                if isinstance(error, LLMRateLimitError):
                    retry_after = error.retry_after

                    if retry_after is not None:
                        if retry_after < 0 or retry_after > MAX_RETRY_AFTER:
                            raise

                        wait_time = retry_after

                    else:
                        retry_after = None

                else:
                    retry_after = None

                if retry_after is None:
                    wait_time = min(
                        INITIAL_BACKOFF * (2 ** attempt),
                        MAX_BACKOFF,
                    )

                    if JITTER:
                        wait_time += random.uniform(0, 1)

                await asyncio.sleep(wait_time)

        raise RuntimeError("Retry attempts exhausted")

    return RunnableLambda(invoke_with_retry)


def apply_timeout(runnable: Runnable) -> Runnable:
    async def invoke_with_timeout(input_data):
        try:
            async with asyncio.timeout(REQUEST_TIMEOUT):
                return await runnable.ainvoke(input_data)

        except TimeoutError as error:
            raise LLMTimeoutError(str(error)) from error

    return RunnableLambda(invoke_with_timeout)
