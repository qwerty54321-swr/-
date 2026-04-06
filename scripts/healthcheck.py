from pathlib import Path
from config import settings

if __name__ == "__main__":
    ok = bool(settings.bot_token) and Path(settings.db_path).exists()
    raise SystemExit(0 if ok else 1)
