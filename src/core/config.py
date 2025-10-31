from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "LHI Base API"
    environment: str = "development"
    version: str = "1.0.0"

    class Config:
        env_file = ".env"


settings = Settings()
