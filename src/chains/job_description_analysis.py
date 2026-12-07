
from src.config.llm import analytical_llm
from src.config.reliability import (
    apply_error_normalization,
    apply_retry,
    apply_timeout,
)
from src.providers.groq import normalize_groq_error
from src.prompts.job_description import (
    job_description_analysis_prompt,
    job_description_parser,
)


job_description_analysis_chain = (
    job_description_analysis_prompt
    | apply_retry(
        apply_timeout(
            apply_error_normalization(
                analytical_llm,
                normalize_groq_error,
            )
        )
    )
    | job_description_parser
)
