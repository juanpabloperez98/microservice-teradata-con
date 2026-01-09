import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    TERADATA_HOST: str = os.getenv("TERADATA_HOST")
    TERADATA_USER: str = os.getenv("TERADATA_USER")
    TERADATA_PASSWORD: str = os.getenv("TERADATA_PASSWORD")
    TERADATA_DATABASE: str = os.getenv("TERADATA_DATABASE")


settings = Settings()
