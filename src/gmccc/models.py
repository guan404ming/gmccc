"""Pydantic models for configuration."""

from pydantic import BaseModel


class JobConfig(BaseModel):
    """Job configuration."""

    name: str
    skill: str
    path: str
    prompt: str = ""
    enabled: bool = False
    timeout: int = 7200  # seconds, default 2 hours

    model_config = {"extra": "forbid"}


class EmailConfig(BaseModel):
    """Gmail SMTP configuration."""

    to: str
    smtp_user: str = "guanmingchiu@gmail.com"
    smtp_password: str = ""
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587


class Config(BaseModel):
    """Top-level configuration."""

    skills_repo: str = "guan404ming/gmccc"
    email: EmailConfig | None = None
    jobs: list[JobConfig]
