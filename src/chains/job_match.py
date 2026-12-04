from src.config.llm import llm
from src.prompts.job_match import (
    job_match_prompt,
    job_match_parser,
)


job_match_chain = (
    job_match_prompt
    | llm
    | job_match_parser
)