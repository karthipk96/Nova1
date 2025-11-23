import os
import logging
from pydantic import Field
from pydantic_settings import BaseSettings

logger = logging.getLogger(__name__)

class Settings(BaseSettings):
    db_host: str = Field(default="db", validation_alias="DB_HOST")
    db_port: int = Field(default=5432, validation_alias="DB_PORT")
    db_user: str = Field(default="novauser", validation_alias="POSTGRES_USER")
    db_password: str = Field(default="novapass", validation_alias="POSTGRES_PASSWORD")
    db_name: str = Field(default="novadb", validation_alias="POSTGRES_DB")
    debug: bool = Field(default=False, validation_alias="DEBUG")
    
    @property
    def sqlalchemy_database_url(self) -> str:
        url = f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        logger.info("Database URL: %s", url)
        return url

    model_config = {
        "env_file": os.path.join(os.path.dirname(__file__), '..', '..', '.env'),
        "env_file_encoding": "utf-8",
        "populate_by_name": True,
        "extra": "ignore",
    }

settings = Settings()
