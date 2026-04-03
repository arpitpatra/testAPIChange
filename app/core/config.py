from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "GitHub Cloud Connector API"
    GITHUB_PAT: str
    GITHUB_API_BASE_URL: str = "https://api.github.com"

    class Config:
        env_file = ".env"

settings = Settings()