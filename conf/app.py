from dataclasses import dataclass
from functools import lru_cache
import os


@dataclass(frozen=True)
class AppSettings:
    app_name: str
    db_path: str
    provider: str
    openai_api_key: str
    openai_base_url: str
    openai_model: str


@lru_cache(maxsize=1)
def get_settings() -> AppSettings:
    return AppSettings(
        app_name=os.getenv("APP_NAME", "ChatMate"),
        db_path=os.getenv("DB_PATH", "chatmate.db"),
        provider=os.getenv("AGENT_PROVIDER", "mock").lower(),
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        openai_base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    )
