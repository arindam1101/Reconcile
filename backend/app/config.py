# Reconcile/backend/app/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path  # <-- New import for path handling
from dotenv import load_dotenv

# --- Step 1: Determine the Absolute Path ---
# Get the directory of the current file (app/config.py)
CONFIG_DIR = Path(__file__).resolve().parent

# Go up one level (to backend/) and look for .env
ENV_FILE_PATH = CONFIG_DIR.parent / ".env"

# --- Step 2: Use load_dotenv with the Absolute Path ---
# This guarantees that the .env file is loaded into os.environ before Pydantic reads it.
load_dotenv(dotenv_path=ENV_FILE_PATH)

class Settings(BaseSettings):
    # Core Application Settings
    PROJECT_NAME: str = "Reconcile Financial Manager"
    API_V1_STR: str = "/api/v1"
    
    # Database Settings
    DATABASE_URL: str = Field(..., env='DATABASE_URL')
    
    # Security Settings (JWT/Authentication)
    SECRET_KEY: str = Field(..., env='SECRET_KEY')
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 

    # Account Aggregator (AA) and Encryption Settings
    SETU_AA_CLIENT_ID: str = Field(..., env='SETU_AA_CLIENT_ID')
    SETU_AA_CLIENT_SECRET: str = Field(..., env='SETU_AA_CLIENT_SECRET') # Now present in .env
    ENCRYPTION_SECRET: str = Field(..., env='ENCRYPTION_SECRET') 

    # --- Step 3: Remove problematic env_file setting ---
    # We no longer need this, as load_dotenv() handled it explicitly.
    model_config = SettingsConfigDict(
        extra='ignore'
    )

settings = Settings()