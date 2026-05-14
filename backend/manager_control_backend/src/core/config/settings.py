from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Vylyv SaaS"
    app_env: str = "development"

    db_host: str = "localhost"
    db_name: str = "app_db"
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_port: int = 5432

    jwt_secret_key: str = "change-me"
    jwt_algorithm: str = "HS256"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
