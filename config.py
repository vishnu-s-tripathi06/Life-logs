from pydantic import SecretStr#type: ignore
from pydantic_settings import BaseSettings,SettingsConfigDict#type: ignore


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
    )

    secret_key : SecretStr
    algorithm:str= "HS256"
    access_token_expire_minutes: int = 30
settings =Settings()# Loaded from .env file
