"""Application configuration classes for StudentPulse AI."""

import os
from datetime import timedelta
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Base configuration shared across environments."""

    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-studentpulse-ai-change-in-prod-9f3c"
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'studentpulse.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = 7200

    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    UPLOAD_FOLDER = str(BASE_DIR / "uploads")
    RESUME_UPLOAD_FOLDER = str(BASE_DIR / "uploads" / "resumes")
    DOCUMENT_UPLOAD_FOLDER = str(BASE_DIR / "uploads" / "documents")
    AVATAR_UPLOAD_FOLDER = str(BASE_DIR / "uploads" / "avatars")
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB max upload
    ALLOWED_RESUME_EXTENSIONS = {"pdf", "docx"}
    ALLOWED_DOCUMENT_EXTENSIONS = {"pdf", "docx", "txt", "md", "png", "jpg", "jpeg"}
    ALLOWED_AVATAR_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    AI_PROVIDER = os.environ.get("AI_PROVIDER", "auto")
    AI_API_KEY = (
        os.environ.get("AI_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
        or os.environ.get("OPENAI_API_KEY")
        or os.environ.get("OLLAMA_API_KEY")
        or os.environ.get("GROQ_API_KEY")
        or ""
    )
    AI_MODEL = os.environ.get("AI_MODEL") or os.environ.get("OLLAMA_MODEL") or ""
    AI_BASE_URL = os.environ.get("AI_BASE_URL") or os.environ.get("OLLAMA_BASE_URL") or ""
    AI_TIMEOUT_SECONDS = int(os.environ.get("AI_TIMEOUT_SECONDS", "25"))
    GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")


class TestingConfig(Config):
    """Configuration for automated pytest runs."""

    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False
    AI_API_KEY = ""
