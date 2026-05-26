from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PinSight"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    upload_dir: str = "uploads"
    public_base_url: str = "http://localhost:8000"

    storage_provider: str = "local"

    aws_access_key_id: str | None = None
    aws_secret_access_key: str | None = None
    aws_region: str = "ca-central-1"
    aws_s3_bucket_name: str | None = None
    aws_s3_public_base_url: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()