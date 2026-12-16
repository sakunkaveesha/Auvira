"""App settings.

Values can be overridden with environment variables, so secrets and
deployment-specific values never need to be written into the code.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "Auvira API"
    version: str = "0.1.0"
    # "mock" until the real AI models are connected (Step 5 of the plan).
    mode: str = os.getenv("AUVIRA_MODE", "mock")


settings = Settings()
