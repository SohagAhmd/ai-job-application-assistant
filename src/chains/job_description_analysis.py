from src.config.llm import analytical_llm
from src.prompts.job_description import (
    job_description_analysis_prompt,
    job_description_parser,
)
from src.config.reliability import apply_retry, apply_timeout


job_description_analysis_chain = (
    job_description_analysis_prompt
    | apply_retry(apply_timeout(analytical_llm))
    | job_description_parser
)