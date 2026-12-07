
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
        return_exceptions=True,
    )

    successful_results = []
    failed_results = []

    for index, result in enumerate(results):
        if isinstance(result, Exception):
            failed_results.append({
                "index": index,
                "error": result,
            })
        else:
            successful_results.append({
                "index": index,
                "result": result,
            })

    return {
        "successful": successful_results,
        "failed": failed_results,
    }
