import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_HOST: str = os.getenv("DB_HOST", "db")
    DB_PORT: int = int(os.getenv("DB_PORT", 5432))
    DB_USER: str = os.getenv("POSTGRES_USER", "novauser")
    DB_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "novapass")
    DB_NAME: str = os.getenv("POSTGRES_DB", "novadb")
    SQLALCHEMY_DATABASE_URL: str = (
        f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

settings = Settings()
