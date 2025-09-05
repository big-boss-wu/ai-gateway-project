# gateway_app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    从 .env 文件中加载应用配置
    """
    PROJECT_NAME: str = "AI Gateway"
    LOG_LEVEL: str = "INFO"

    # 新增JWT配置项
    JWT_SECRET_KEY: str = "default_secret"
    JWT_ALGORITHM: str = "HS256"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding='utf-8'
    )


settings = Settings()