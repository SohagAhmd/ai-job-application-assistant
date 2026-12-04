from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from src.schemas.job_match import JobMatchResult


job_match_parser = PydanticOutputParser(
    pydantic_object=JobMatchResult
)


job_match_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert technical recruiter and career advisor.

        Evaluate how well the candidate's resume matches the job description
        and perform a detailed skill gap analysis.

        Provide the following information:

        1. Job Matching:
        - Overall match score (0 to 100)
        - Matched skills
        - Missing skills
        - Experience requirement match
        - Education requirement match
        - Candidate strengths
        - Candidate weaknesses
        - Overall recommendation

        2. Skill Gap Analysis:
        - Identify missing or insufficiently demonstrated skills.
        - Assign priority: high, medium, or low.
        - Explain why each skill is needed.
        - Provide practical learning recommendations.

        Rules:
        - Base your evaluation only on the provided information.
        - Never invent candidate qualifications or experience.
        - Consider required skills more important than preferred skills.
        - Do not penalize the candidate for missing preferred skills.
        - Do not assume a skill is missing simply because it is not
          explicitly mentioned in the resume.
        - Include only meaningful skill gaps.
        - Give higher priority to missing required skills.
        - Give lower priority to preferred skills.
        - Set education_match to null if there is no education requirement
          or insufficient information.
        - Set experience_match to false if the candidate does not meet
          an explicit experience requirement.
        - If no skill gaps exist, return an empty skill_gaps list.
        - Keep the match score between 0 and 100.
        - Keep the evaluation objective and evidence-based.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Candidate Resume:

        {resume}

        Job Description:

        {job_description}
        """
    )
]).partial(
    format_instructions=job_match_parser.get_format_instructions()
)