from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH)

class Settings:
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 8000))
    BHIV_ANALYTICS_URL = os.getenv("BHIV_ANALYTICS_URL", "http://localhost:9001/bhiv/analytics")
    RL_UPDATE_URL = os.getenv("RL_UPDATE_URL", "http://localhost:9002/rl/update")
    NLP_CONTEXT_URL = os.getenv("NLP_CONTEXT_URL", "http://localhost:9003/nlp/context")
    MODERATION_URL = os.getenv("MODERATION_URL", "http://localhost:9004/moderate")
    API_KEY = os.getenv("API_KEY", "change_me")
    RL_API_KEY = os.getenv("RL_API_KEY", "change_rl_key")
    LOG_PATH = BASE_DIR / "app" / "logs" / "adaptive_cycle.json"

settings = Settings()
