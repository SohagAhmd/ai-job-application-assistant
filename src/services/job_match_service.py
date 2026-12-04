from src.chains.resume_analysis import resume_analysis_chain
from src.chains.job_description_analysis import (
    job_description_analysis_chain,
)
from src.chains.job_match import job_match_chain


def match_resume_to_job(
    resume_text: str,
    job_description_text: str,
):
    resume_result = resume_analysis_chain.invoke({
        "resume": resume_text
    })

    job_description_result = job_description_analysis_chain.invoke({
        "job_description": job_description_text
    })

    match_result = job_match_chain.invoke({
        "resume": resume_result.model_dump_json(indent=2),
        "job_description": job_description_result.model_dump_json(indent=2),
    })

    return match_result