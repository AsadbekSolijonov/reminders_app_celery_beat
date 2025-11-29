import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
env_path = os.path.join(BASE_DIR, '.env')


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=env_path, env_file_encoding='utf-8', extra='ignore')

    # Django Secret
    DJANGO_SECRET_KEY: str
    DJANGO_DEBUG: bool
    DJANGO_ALLOWED_HOSTS: list[str]
    TIME_ZONE: str

    # Postgres Secret
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: str

    # Email Secret
    EMAIL_HOST: str
    EMAIL_PORT: str
    EMAIL_HOST_USER: str
    EMAIL_HOST_PASSWORD: str
    EMAIL_USE_TLS: bool
    EMAIL_USE_SSL: bool
    DEFAULT_FROM_EMAIL: str

    # Celery Secret
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str


secret = Settings()

if __name__ == "__main__":
    print(secret.DJANGO_SECRET_KEY)
    print(secret.DJANGO_DEBUG)
    print(secret.DJANGO_ALLOWED_HOSTS)
    print(secret.POSTGRES_DB)
    print(secret.POSTGRES_USER)
    print(secret.POSTGRES_PASSWORD)
    print(secret.POSTGRES_HOST)
    print(secret.POSTGRES_PORT)
