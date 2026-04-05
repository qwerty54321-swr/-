"""Placeholder migration script for future schema changes."""

from config import settings
from database import Database

if __name__ == "__main__":
    db = Database(settings.db_path)
    db.init()
    print("migrations applied")
