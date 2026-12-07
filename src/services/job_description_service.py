
from src.chains.job_description_analysis import (
    job_description_analysis_chain,
)
from src.config.concurrency import llm_semaphore


async def analyze_job_description(job_description_text: str):
    async with llm_semaphore:
        result = await job_description_analysis_chain.ainvoke({
            "job_description": job_description_text
        })

    return result
