from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Torrent API"
    debug: bool = True
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/torrent_db"
    secret_key: str = "change-me-in-production"
    redis_url: str = "redis://localhost:6379"
    upload_dir: str = "uploads"

    model_config = {"env_file": ".env"}

settings = Settings()