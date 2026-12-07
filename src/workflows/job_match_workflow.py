
import asyncio

from src.chains.job_match import job_match_chain
from src.config.concurrency import llm_semaphore
from src.services.resume_service import analyze_resume
from src.services.job_description_service import analyze_job_description


async def match_resume_to_job(
    resume_text: str,
    job_description_text: str,
):
    resume_result, job_description_result = await asyncio.gather(
        analyze_resume(resume_text),
        analyze_job_description(job_description_text),
    )

    async with llm_semaphore:
        match_result = await job_match_chain.ainvoke({
            "resume": resume_result.model_dump_json(indent=2),
            "job_description": job_description_result.model_dump_json(indent=2),
        })

    return match_result
