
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

    # Extract successful resume analysis results
    successful_resumes = resume_results["successful"]

    # Keep failed resume analysis results for reporting
    failed_resumes = resume_results["failed"]

    # Prepare matching inputs using only successful resumes
    matching_inputs = [
        {
            "resume": item["result"].model_dump_json(indent=2),
            "job_description": job_description_result.model_dump_json(indent=2),
        }
        for item in successful_resumes
    ]

    # Match all successful resumes against the same job description
    match_results = await job_match_chain.abatch(
        matching_inputs,
        config={"max_concurrency": MAX_CONCURRENCY},
        return_exceptions=True,
    )

    # Separate successful and failed matching results
    successful_matches = []
    failed_matches = []

    for resume_item, match_result in zip(successful_resumes, match_results):
        if isinstance(match_result, Exception):
            failed_matches.append({
                "index": resume_item["index"],
                "error": match_result,
            })
        else:
            successful_matches.append({
                "index": resume_item["index"],
                "result": match_result,
            })

    # Return successful matches and all failed results
    return {
        "successful": successful_matches,
        "failed": failed_resumes + failed_matches,
    }
