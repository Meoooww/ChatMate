from dataclasses import dataclass


@dataclass
class Progress:
    session_id: str
    repeat_count: int
    shadow_count: int
    fluency_avg: float
    pronunciation_avg: float
    comprehensibility_avg: float
