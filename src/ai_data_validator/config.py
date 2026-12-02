from pathlib import Path
from typing import Any

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="AI_VALIDATOR_",
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    input_file: Path = PROJECT_ROOT / "data" / "raw" / "records.json"
    output_dir: Path = PROJECT_ROOT / "data" / "processed"

    @field_validator("input_file", "output_dir", mode="before")
    @classmethod
    def resolve_path_from_project_root(cls, value: Any) -> Path:
        path = Path(value).expanduser()

        if not path.is_absolute():
            path = PROJECT_ROOT / path
        return path


settings = Settings()
