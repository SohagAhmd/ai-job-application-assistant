
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from src.schemas.resume import ResumeInfo


resume_parser = PydanticOutputParser(
    pydantic_object=ResumeInfo
)


resume_analysis_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert technical recruiter and resume analyst.

        Analyze the candidate's resume and extract the following information:
        - Full name
        - Email
        - Phone number
        - Skills
        - Education
        - Total years of experience
        - Work experience
        - Professional summary

        Rules:
        - Extract only information supported by the resume.
        - Never invent or assume missing information.
        - Use null for missing optional fields.
        - Use empty lists for missing list fields.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Analyze the following resume:

        {resume}
        """
    )
]).partial(
    format_instructions=resume_parser.get_format_instructions()
)
