from random import uniform

from agent.runtime.provider.factory import build_provider
from agent.workflow.coach_workflow import CoachWorkflow
from application.logic.chat.api import Api
from dao.session_dao import SessionDAO
from entity.model.chat_message import ChatMessage
from entity.model.progress import Progress
from entity.param import CompletionsParam


class ApiImpl(Api):
    def __init__(self, dao: SessionDAO) -> None:
        self.dao = dao
        self.workflow = CoachWorkflow(provider=build_provider())

    def completions(self, req: CompletionsParam) -> list[ChatMessage]:
        self.dao.create_session_if_not_exists(req.session_id, req.user_name)
        self.dao.append_message(req.session_id, "user", req.input, req.action)
        self.dao.bump_action_counter(req.session_id, req.action)

        history = self.dao.list_recent_messages(req.session_id)
        events = self.workflow.run(
            user_name=req.user_name,
            action=req.action,
            user_input=req.input,
            history=history,
        )

        for event in events:
            if event.role == "assistant" and event.message and not event.message.startswith("[stage]"):
                self.dao.append_message(req.session_id, "assistant", event.message, req.action)

        # Minimal scoring placeholder for MVP; replace with ASR+evaluator later.
        fluency = uniform(0.55, 0.9)
        pronunciation = uniform(0.55, 0.9)
        comprehensibility = uniform(0.55, 0.9)
        self.dao.update_scores(req.session_id, fluency, pronunciation, comprehensibility)
        return events

    def summary(self, session_id: str) -> Progress:
        return self.dao.get_progress(session_id)
