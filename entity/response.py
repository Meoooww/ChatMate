from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class SessionSummaryResponse(BaseModel):
    session_id: str
    repeat_count: int
    shadow_count: int
    fluency_avg: float
    pronunciation_avg: float
    comprehensibility_avg: float
