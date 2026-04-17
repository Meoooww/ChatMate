from openai import OpenAI

from agent.runtime.provider.base import AgentProvider


class OpenAIProvider(AgentProvider):
    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        if not api_key:
            raise ValueError("OPENAI_API_KEY is required when AGENT_PROVIDER=openai")

        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model

    def generate(self, system_prompt: str, messages: list[dict[str, str]]) -> str:
        chat_messages = [{"role": "system", "content": system_prompt}] + messages
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=chat_messages,
            temperature=0.3,
        )
        content = resp.choices[0].message.content
        return content or ""
