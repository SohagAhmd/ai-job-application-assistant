
from langchain_core.rate_limiters import InMemoryRateLimiter


llm_rate_limiter = InMemoryRateLimiter(
    requests_per_second=0.5,
    check_every_n_seconds=0.1,
    max_bucket_size=5,
)
