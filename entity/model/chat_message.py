from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class WorkflowMeta:
    stage: str
    note: str = ""


@dataclass
class ChatMessage:
    user_name: str
    role: str
    message: str
    is_final: bool = False
    debug_info: str = ""
    workflow: WorkflowMeta | None = None
    event_time: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> dict:
        workflow = None
        if self.workflow:
            workflow = {"stage": self.workflow.stage, "note": self.workflow.note}

        return {
            "user_name": self.user_name,
            "role": self.role,
            "message": self.message,
            "is_final": self.is_final,
            "debug_info": self.debug_info,
            "workflow": workflow,
            "event_time": self.event_time,
        }
