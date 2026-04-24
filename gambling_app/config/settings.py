
import os
from dotenv import load_dotenv

class Settings:
    def __init__(self):
        # Load environment variables from .env at project root
        load_dotenv()

        # Application settings
        self.APP_NAME = self._require("APP_NAME")
        self.APP_ENV = os.getenv("APP_ENV", "dev")
        self.APP_DEBUG = self._parse_bool(os.getenv("APP_DEBUG", "false"))

        # Database settings
        self.DB_HOST = self._require("DB_HOST")
        self.DB_PORT = int(os.getenv("DB_PORT", 3306))
        self.DB_NAME = self._require("DB_NAME")
        self.DB_USER = self._require("DB_USER")
        self.DB_PASSWORD = self._require("DB_PASSWORD")
        self.DB_CHARSET = os.getenv("DB_CHARSET", "utf8mb4")
        self.DB_AUTOCOMMIT = self._parse_bool(os.getenv("DB_AUTOCOMMIT", "true"))

        # Session defaults
        self.SESSION_DEFAULT_WIN_PROBABILITY = float(os.getenv("SESSION_DEFAULT_WIN_PROBABILITY", 0.5))
        self.SESSION_DEFAULT_MAX_GAMES = int(os.getenv("SESSION_DEFAULT_MAX_GAMES", 100))
        self.SESSION_DEFAULT_MAX_MINUTES = int(os.getenv("SESSION_DEFAULT_MAX_MINUTES", 60))
        self.VALIDATION_STRICT_MODE = self._parse_bool(os.getenv("VALIDATION_STRICT_MODE", "true"))

        # Stake limits
        self.MIN_INITIAL_STAKE = float(os.getenv("MIN_INITIAL_STAKE", 10.0))
        self.MAX_INITIAL_STAKE = float(os.getenv("MAX_INITIAL_STAKE", 10000.0))

    def _require(self, key: str) -> str:
        """Ensure a mandatory environment variable is present."""
        value = os.getenv(key)
        if value is None or value.strip() == "":
            raise ValueError(f"Missing required environment variable: {key}")
        return value

    def _parse_bool(self, value: str) -> bool:
        """Convert string to boolean safely."""
        return str(value).lower() in ("1", "true", "yes", "on")

# Create a global settings object
settings = Settings()
