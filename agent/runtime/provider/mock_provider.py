from agent.runtime.provider.base import AgentProvider


class MockProvider(AgentProvider):
    def generate(self, system_prompt: str, messages: list[dict[str, str]]) -> str:
        user_input = ""
        for msg in reversed(messages):
            if msg["role"] == "user":
                user_input = msg["content"]
                break

        return (
            "Task repetition: 请你先用英语说 60 秒，再压缩为 30 秒，主题是: "
            f"{user_input}.\n"
            "Shadowing: 先跟读这句 3 遍 - 'I used to hesitate, but now I speak more clearly every day.'\n"
            "Correction: 注意过去经历可用 'used to', 句子节奏保持 4-6 个词一停顿。\n"
            "Question: 你愿意先发 60 秒版本，还是先做跟读版本?"
        )
