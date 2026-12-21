import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "CaseMind Sentinel"
    version: str = "1.0.0"
    subtitle: str = "Police AI Investigation Platform"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(app_name=os.getenv("APP_NAME", "CaseMind Sentinel"), version=os.getenv("APP_VERSION", "1.0.0"), subtitle=os.getenv("APP_SUBTITLE", "Police AI Investigation Platform"))

settings = Settings.from_env()
