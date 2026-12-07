
import asyncio

from src.chains.job_match import job_match_chain
from src.services.resume_batch_service import analyze_resumes
from src.services.job_description_service import analyze_job_description


MAX_CONCURRENCY = 5


async def screen_resumes_for_job(
    resume_texts: list[str],
    job_description_text: str,
):
    # Analyze resumes and job description concurrently
    resume_results, job_description_result = await asyncio.gather(
        analyze_resumes(resume_texts),
        analyze_job_description(job_description_text),
    )

    # Prepare inputs for matching
    matching_inputs = [
        {
            "resume": resume_result.model_dump_json(indent=2),
            "job_description": job_description_result.model_dump_json(indent=2),
        }
        for resume_result in resume_results
    ]

    # Match all resumes against the same job description
    match_results = await job_match_chain.abatch(
        matching_inputs,
        config={"max_concurrency": MAX_CONCURRENCY},
    )

    return match_results
