from src.chains.resume_analysis import resume_analysis_chain


def analyze_resume(resume_text: str):
    result = resume_analysis_chain.invoke({
        "resume": resume_text
    })

    return result