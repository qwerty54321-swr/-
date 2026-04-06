from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    welcome_image_path: str = os.getenv("WELCOME_IMAGE_PATH", "assets/leak_osint.png")
    admin_username: str = os.getenv("ADMIN_USERNAME", "")
    log_dir: str = os.getenv("LOG_DIR", "logs")
    db_path: str = os.getenv("DB_PATH", "bot.db")
    requests_per_second: int = int(os.getenv("RATE_LIMIT_RPS", "10"))
    hibp_api_key: str = os.getenv("HIBP_API_KEY", "")


settings = Settings()
