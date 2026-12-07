
from src.config.llm import analytical_llm
from src.config.reliability import (
    apply_error_normalization,
    apply_retry,
    apply_timeout,
)
from src.providers.groq import normalize_groq_error
from src.prompts.resume import resume_analysis_prompt, resume_parser


resume_analysis_chain = (
    resume_analysis_prompt
    | apply_retry(
        apply_timeout(
            apply_error_normalization(
                analytical_llm,
                normalize_groq_error,
            )
        )
    )
    | resume_parser
)
