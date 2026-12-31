import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "cybershield-kalam-innovista-2026-secure-key")
    _db_url = os.getenv("DATABASE_URL", "")
    if _db_url.startswith("postgres://"):
        _db_url = _db_url.replace("postgres://", "postgresql://", 1)
    SQLALCHEMY_DATABASE_URI = _db_url or f"sqlite:///{BASE_DIR / 'cybershield.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # CORS Origin configuration
    # Allows the live Vercel frontend and local dev servers by default.
    # Override anytime via comma-separated CORS_ORIGINS environment variable.
    _default_cors_origins = [
        "https://frontend-lilac-kappa-98.vercel.app",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    _cors_env = os.getenv("CORS_ORIGINS", "")
    if _cors_env:
        _parsed = [o.strip().rstrip("/") for o in _cors_env.split(",") if o.strip()]
        CORS_ORIGINS = "*" if _parsed == ["*"] else _parsed
    else:
        CORS_ORIGINS = _default_cors_origins
    
    # Security limits
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024  # 2MB max request payload
    REQUEST_TIMEOUT_SECONDS = 5
    
    # Model storage path
    MODEL_DIR = BASE_DIR / "ml" / "models"
    
    # External threat intelligence adapter (Optional - reads exclusively from env)
    GOOGLE_SAFE_BROWSING_API_KEY = os.getenv("GOOGLE_SAFE_BROWSING_API_KEY", None)
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY", None)
    
    # SSRF Protection
    ALLOWED_SCHEMES = {"http", "https"}
    MAX_REDIRECTS = 3
    CONNECT_TIMEOUT = 3.0
    READ_TIMEOUT = 3.0
