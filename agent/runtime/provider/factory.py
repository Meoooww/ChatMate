from conf.app import get_settings
from agent.runtime.provider.base import AgentProvider
from agent.runtime.provider.mock_provider import MockProvider
from agent.runtime.provider.openai_provider import OpenAIProvider


def build_provider() -> AgentProvider:
    settings = get_settings()
    if settings.provider == "openai":
        return OpenAIProvider(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            model=settings.openai_model,
        )

    return MockProvider()
