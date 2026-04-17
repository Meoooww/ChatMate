from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class CompletionsParam(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    session_id: str
    input: str
    user_name: str = "learner"
    action: Literal["start", "repeat", "shadow", "review"] = "start"


class FeedbackParam(BaseModel):
    session_id: str
    rating: int = Field(ge=-1, le=1)
    comment: str = ""
