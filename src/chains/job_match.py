from src.config.llm import analytical_llm
from src.prompts.job_match import (
    job_match_prompt,
    job_match_parser,
)
from src.config.reliability import apply_retry, apply_timeout



job_match_chain = (
    job_match_prompt
    | apply_retry(apply_timeout(analytical_llm))
    | job_match_parser
)