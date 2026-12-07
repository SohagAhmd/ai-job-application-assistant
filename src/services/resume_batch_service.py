
from src.chains.resume_analysis import resume_analysis_chain


MAX_CONCURRENCY = 5


async def analyze_resumes(resume_texts: list[str]):
    inputs = [
        {"resume": resume_text}
        for resume_text in resume_texts
    ]

    results = await resume_analysis_chain.abatch(
        inputs,
        config={"max_concurrency": MAX_CONCURRENCY},
    )

    return results
