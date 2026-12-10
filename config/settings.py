# config/settings.py

from pathlib import Path
from pydantic_settings import BaseSettings


# ---------------------------------------------------------
# Base Directory
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------
# Storage Directories
# ---------------------------------------------------------

STORAGE_DIR = BASE_DIR / "storage"
DATABASE_DIR = STORAGE_DIR / "database"
LOG_DIR = STORAGE_DIR / "logs"
EMBEDDINGS_DIR = STORAGE_DIR / "embeddings"
SNAPSHOT_DIR = STORAGE_DIR / "snapshots"

# Ensure storage structure exists
for path in [
    STORAGE_DIR,
    DATABASE_DIR,
    LOG_DIR,
    EMBEDDINGS_DIR,
    SNAPSHOT_DIR,
]:
    path.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------
# Settings Class
# ---------------------------------------------------------

class Settings(BaseSettings):
    """
    Global application settings.
    Loaded from environment variables or .env file.
    """

    # ------------------------
    # General
    # ------------------------
    APP_NAME: str = "AI Surveillance Analytics Platform"
    DEBUG: bool = False

    # ------------------------
    # Model Paths
    # ------------------------
    DETECTION_MODEL_PATH: str = str(
        BASE_DIR / "yolov8n.pt"
    )

    EMBEDDING_MODEL_PATH: str = str(
        BASE_DIR / "models" / "embedding" / "w600k_r50.onnx"
    )

    # ------------------------
    # Detection Parameters
    # ------------------------
    DETECTION_CONFIDENCE: float = 0.5
    DETECTION_IOU: float = 0.4

    # ------------------------
    # Recognition Parameters
    # ------------------------
    SIMILARITY_THRESHOLD: float = 0.5

    # ------------------------
    # Database
    # ------------------------
    DATABASE_URL: str = f"sqlite:///{DATABASE_DIR / 'app.db'}"

    # ------------------------
    # Logging
    # ------------------------
    LOG_LEVEL: str = "INFO"
    LOG_FILE_PATH: str = str(LOG_DIR / "app.log")

    # ------------------------
    # Embeddings
    # ------------------------
    FAISS_INDEX_PATH: str = str(EMBEDDINGS_DIR / "faiss.index")
    FAISS_ID_MAP_PATH: str = str(EMBEDDINGS_DIR / "id_map.json")

    # ------------------------
    # Snapshots
    # ------------------------
    SNAPSHOT_DIR_PATH: str = str(SNAPSHOT_DIR)

    # ------------------------
    # Environment Config
    # ------------------------
    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
    }


# Global settings instance
settings = Settings()