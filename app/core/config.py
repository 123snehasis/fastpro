from pathlib import Path
from typing import Optional

from pydantic import BaseSettings, Field, root_validator


class Settings(BaseSettings):
    database_url: Optional[str] = Field(None, env="DATABASE_URL")
    database_host: Optional[str] = Field(None, env="DATABASE_HOST")
    database_port: Optional[int] = Field(None, env="DATABASE_PORT")
    database_name: Optional[str] = Field(None, env="DATABASE_NAME")
    database_user: Optional[str] = Field(None, env="DATABASE_USER")
    database_password: Optional[str] = Field(None, env="DATABASE_PASSWORD")

    @property
    def sqlalchemy_url(self) -> str:
        if self.database_url:
            return self.database_url
        return (
            f"postgresql://{self.database_user}:{self.database_password}@"
            f"{self.database_host}:{self.database_port}/{self.database_name}"
        )

    @root_validator(pre=True)
    def validate_database_source(cls, values):
        if values.get("DATABASE_URL") or values.get("database_url"):
            return values

        required_fields = [
            "database_host",
            "database_port",
            "database_name",
            "database_user",
            "database_password",
        ]
        missing = [field for field in required_fields if not values.get(field)]
        if missing:
            raise ValueError(f"Missing database configuration: {', '.join(missing)}")
        return values

    class Config:
        env_file = Path(__file__).resolve().parents[2] / ".env"
        env_file_encoding = "utf-8"
        env_file = env_file if env_file.exists() else None


settings = Settings()
