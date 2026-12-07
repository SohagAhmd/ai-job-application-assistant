
import asyncio

from langchain_core.runnables import Runnable, RunnableLambda


REQUEST_TIMEOUT = 30

MAX_RETRIES = 3

INITIAL_BACKOFF = 1
MAX_BACKOFF = 8

JITTER = True


def apply_retry(runnable: Runnable) -> Runnable:
    return runnable.with_retry(
        stop_after_attempt=MAX_RETRIES + 1,
        wait_exponential_jitter=True,
        exponential_jitter_params={
            "initial": INITIAL_BACKOFF,
            "max": MAX_BACKOFF,
            "exp_base": 2,
            "jitter": 1 if JITTER else 0,
        },
    )


def apply_timeout(runnable: Runnable) -> Runnable:
    async def invoke_with_timeout(input_data):
        async with asyncio.timeout(REQUEST_TIMEOUT):
            return await runnable.ainvoke(input_data)

    return RunnableLambda(invoke_with_timeout)
