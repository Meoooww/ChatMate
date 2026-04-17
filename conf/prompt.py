from dataclasses import dataclass
from pathlib import Path
from functools import lru_cache

import yaml


@dataclass(frozen=True)
class PromptConfig:
    system_prompt: str
    scoring_weights: dict[str, float]


@lru_cache(maxsize=1)
def get_prompt_config() -> PromptConfig:
    root = Path(__file__).resolve().parents[1]
    conf_path = root / "conf" / "prompts.yaml"
    with conf_path.open("r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}

    return PromptConfig(
        system_prompt=raw.get("system_prompt", "You are a helpful English speaking coach."),
        scoring_weights=raw.get("scoring_weights", {"fluency": 0.5, "pronunciation": 0.5}),
    )
