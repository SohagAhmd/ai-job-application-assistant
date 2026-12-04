from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from src.schemas.job_description import JobDescriptionInfo


job_description_parser = PydanticOutputParser(
    pydantic_object=JobDescriptionInfo
)


job_description_analysis_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert technical recruiter and job description analyst.

        Analyze the job description and extract the following information:
        - Job title
        - Company name
        - Required skills
        - Preferred skills
        - Required experience
        - Education requirements
        - Key responsibilities
        - Job summary

        Rules:
        - Extract only information explicitly supported by the job description.
        - Never invent or assume missing information.
        - Use null for missing optional fields.
        - Use empty lists for missing list fields.
        - Clearly distinguish required skills from preferred skills.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following job description:

        {job_description}
        """
    )
]).partial(
    format_instructions=job_description_parser.get_format_instructions()
)