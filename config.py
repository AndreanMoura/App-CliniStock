import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_key_123")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # SQLite local — muda automaticamente no Render para PostgreSQL
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///database.db")

    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://")

    SQLALCHEMY_DATABASE_URI = DATABASE_URL
