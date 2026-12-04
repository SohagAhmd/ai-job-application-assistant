
from src.config.llm import llm
from src.prompts.resume import resume_analysis_prompt, resume_parser


resume_analysis_chain = (
    resume_analysis_prompt
    | llm
    | resume_parser
)
