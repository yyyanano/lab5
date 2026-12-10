from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "devops-lab5"

settings = Settings()
