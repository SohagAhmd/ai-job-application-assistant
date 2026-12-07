from src.config.llm import analytical_llm
from src.prompts.resume import resume_analysis_prompt, resume_parser
from src.config.reliability import apply_retry, apply_timeout


resume_analysis_chain = (
    resume_analysis_prompt
    | apply_retry(apply_timeout(analytical_llm))
    | resume_parser
)