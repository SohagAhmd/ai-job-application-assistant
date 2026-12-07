
from src.chains.resume_analysis import resume_analysis_chain
from src.config.concurrency import llm_semaphore


async def analyze_resume(resume_text: str):
    async with llm_semaphore:
        result = await resume_analysis_chain.ainvoke({
            "resume": resume_text
        })

    return result
