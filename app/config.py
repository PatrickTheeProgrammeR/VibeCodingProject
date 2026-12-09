from datetime import datetime
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: str = ""
    openai_model: str = "gpt-5.6-luna"
    access_key_sha256: str = ""
    access_expires_at: str = "2026-12-20T23:59:59Z"
    service_enabled: bool = True
    max_input_chars: int = 1500
    max_history_messages: int = 10
    max_output_tokens: int = 2500
    rate_limit_per_min: int = 20
    openai_timeout_s: float = 25.0

    @property
    def expires_at(self) -> datetime:
        return datetime.fromisoformat(self.access_expires_at.replace("Z", "+00:00"))

    @property
    def max_body_bytes(self) -> int:
        # limit odrzucany przed parsowaniem: wszystkie wiadomości * 4 B/znak + narzut JSON
        return self.max_input_chars * (self.max_history_messages + 1) * 4 + 4096


@lru_cache
def get_settings() -> Settings:
    return Settings()
