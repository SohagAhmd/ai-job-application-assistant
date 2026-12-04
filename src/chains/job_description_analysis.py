from src.config.llm import llm
from src.prompts.job_description import (
    job_description_analysis_prompt,
    job_description_parser,
)


job_description_analysis_chain = (
    job_description_analysis_prompt
    | llm
    | job_description_parser
)