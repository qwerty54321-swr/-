import base64
import logging
import os
import re
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime, timedelta


SENSITIVE = [re.compile(r"\b\d{6,}\b"), re.compile(r"token=\S+", re.IGNORECASE)]


class SensitiveFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        msg = str(record.getMessage())
        for pattern in SENSITIVE:
            msg = pattern.sub("[REDACTED]", msg)
        record.msg = base64.b64encode(msg.encode("utf-8")).decode("ascii")
        record.args = ()
        return True


def cleanup_old_logs(log_dir: str, days: int = 7) -> None:
    root = Path(log_dir)
    if not root.exists():
        return
    threshold = datetime.utcnow() - timedelta(days=days)
    for fp in root.glob("*.log*"):
        if datetime.utcfromtimestamp(fp.stat().st_mtime) < threshold:
            fp.unlink(missing_ok=True)


def setup_logger(log_dir: str) -> logging.Logger:
    os.makedirs(log_dir, exist_ok=True)
    cleanup_old_logs(log_dir)

    logger = logging.getLogger("secbot")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")

    app_handler = RotatingFileHandler(f"{log_dir}/app.log", maxBytes=1_000_000, backupCount=5)
    app_handler.setFormatter(formatter)
    app_handler.addFilter(SensitiveFilter())

    err_handler = RotatingFileHandler(f"{log_dir}/errors.log", maxBytes=1_000_000, backupCount=5)
    err_handler.setLevel(logging.ERROR)
    err_handler.setFormatter(formatter)
    err_handler.addFilter(SensitiveFilter())

    stream = logging.StreamHandler()
    stream.setFormatter(formatter)

    logger.addHandler(app_handler)
    logger.addHandler(err_handler)
    logger.addHandler(stream)

    return logger
