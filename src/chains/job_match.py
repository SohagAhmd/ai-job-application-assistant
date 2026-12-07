
from src.config.llm import analytical_llm
from src.config.reliability import (
    apply_error_normalization,
    apply_retry,
    apply_timeout,
)
from src.providers.groq import normalize_groq_error
from src.prompts.job_match import (
    job_match_prompt,
    job_match_parser,
)


job_match_chain = (
    job_match_prompt
    | apply_retry(
        apply_timeout(
            apply_error_normalization(
                analytical_llm,
                normalize_groq_error,
            )
        )
    )
    | job_match_parser
)
