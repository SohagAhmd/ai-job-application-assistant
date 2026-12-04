from src.chains.job_description_analysis import (
    job_description_analysis_chain,
)


def analyze_job_description(job_description: str):
    result = job_description_analysis_chain.invoke({
        "job_description": job_description
    })

    return result