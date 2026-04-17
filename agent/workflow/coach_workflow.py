from conf.prompt import get_prompt_config
from entity.model.chat_message import ChatMessage, WorkflowMeta
from agent.runtime.provider.base import AgentProvider
from agent.workflow.api import Runner


class CoachWorkflow(Runner):
    def __init__(self, provider: AgentProvider) -> None:
        self.provider = provider
        self.prompt_config = get_prompt_config()

    def run(self, *, user_name: str, action: str, user_input: str, history: list[dict[str, str]]) -> list[ChatMessage]:
        stage_msg = ChatMessage(
            user_name="ChatMate",
            role="assistant",
            message=f"[stage] running {action} workflow",
            workflow=WorkflowMeta(stage="workflow_start", note=action),
        )

        instruction = self._build_instruction(action=action, user_input=user_input)
        messages = history + [{"role": "user", "content": instruction}]
        generated = self.provider.generate(self.prompt_config.system_prompt, messages)

        content_msg = ChatMessage(
            user_name="ChatMate",
            role="assistant",
            message=generated.strip(),
            workflow=WorkflowMeta(stage="coach_reply", note=action),
        )

        final_msg = ChatMessage(
            user_name="ChatMate",
            role="assistant",
            message="[stage] completed",
            is_final=True,
            workflow=WorkflowMeta(stage="workflow_done", note=action),
        )
        return [stage_msg, content_msg, final_msg]

    def _build_instruction(self, *, action: str, user_input: str) -> str:
        if action == "repeat":
            return (
                "Run task repetition coaching. Ask learner to retell the same idea in 60s/40s/20s with one correction. "
                f"Learner topic: {user_input}"
            )
        if action == "shadow":
            return (
                "Run shadowing coaching. Provide one short native-like line, stress hints, and 3-step practice. "
                f"Learner topic: {user_input}"
            )
        if action == "review":
            return (
                "Run concise weekly review. Include fluency, pronunciation, comprehensibility and next-week plan. "
                f"Learner note: {user_input}"
            )

        return (
            "Run start session coaching. Give one warm-up, one repetition task, one shadowing task and one follow-up question. "
            f"Learner input: {user_input}"
        )
