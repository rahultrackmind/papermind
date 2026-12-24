from pydantic import BaseModel
import httpx
from langchain_core.runnables import Runnable
from langchain_ollama import ChatOllama

from papermind.config import get_settings

# 408 Request Timeout
# 429 Too Many Requests (rate limit)
# 500 Internal Server Error
# 503 Service Unavailable (busy / restarting)
# 504 Gateway Timeout
RETRYABLE_STATUS = {408, 429, 500, 503, 504}

def is_transient(exc: BaseException) -> bool:
    if isinstance(exc, (httpx.TimeoutException, httpx.NetworkError, TimeoutError, ConnectionError)):
        return True
    status = getattr(exc, "status_code", None)
    return isinstance(status, int) and status in RETRYABLE_STATUS

def local_model(model: str | None = None, temperature:float = 0.0) -> ChatOllama:
    s = get_settings()
    return ChatOllama(
        model = model or s.chat_model,
        base_url=s.ollama_base_url,
        temperature=temperature,
        reasoning=s.reasoning or False,
        num_ctx=s.ollama_num_ctx,
        client_kwargs={"timeout":s.llm_timeout_s}
    )

def _protect(primary:Runnable, backup: Runnable) -> Runnable:
    s = get_settings()
    return primary.with_retry(
        retry_if_exception_type=is_transient,
        stop_after_attempt=s.llm_max_retries + 1,
        wait_exponential_jitter=True
    ).with_fallbacks([backup])

def chat_model(temperature: float = 0.0) -> Runnable:
    s = get_settings()
    primary = local_model(temperature=temperature)
    backup = local_model(model=s.fast_model, temperature=temperature)
    return _protect(primary, backup)

def structured_model(schema: type[BaseModel]) -> Runnable:
    s = get_settings()
    return _protect(local_model().with_structured_output(schema), local_model(s.fast_model).with_structured_output(schema))