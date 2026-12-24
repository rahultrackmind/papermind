import os
from papermind.config import get_settings

def setup_tracing() -> None:
    s = get_settings()
    key = s.langsmith_api_key.get_secret_value() if s.langsmith_api_key else ""
    if s.langsmith_tracing and key:
        os.environ["LANGSMITH_TRACING"] = "true"
        os.environ["LANGSMITH_API_KEY"] = key
        os.environ["LANGSMITH_AGENT_ID"] = s.langsmith_agent_id
        os.environ["LANGSMITH_AGENT_ENVIRONMENT"] = s.langsmith_agent_environment
        os.environ["LANGSMITH_ENDPOINT"] = s.langsmith_endpoint
    else:
        os.environ["LANGSMITH_TRACING"] = False