import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Iterator, Optional


@dataclass
class Session:
    user_id: int
    path: str = "main"
    selected_service: str = ""


class Database:
    def __init__(self, path: str) -> None:
        self.path = path

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.path)
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def init(self) -> None:
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS sessions (
                    user_id INTEGER PRIMARY KEY,
                    path TEXT NOT NULL,
                    selected_service TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS stats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    action TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def upsert_session(self, session: Session) -> None:
        with self.connect() as conn:
            conn.execute(
                """
                INSERT INTO sessions(user_id, path, selected_service)
                VALUES (?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    path=excluded.path,
                    selected_service=excluded.selected_service
                """,
                (session.user_id, session.path, session.selected_service),
            )

    def get_session(self, user_id: int) -> Optional[Session]:
        with self.connect() as conn:
            row = conn.execute(
                "SELECT user_id, path, selected_service FROM sessions WHERE user_id=?", (user_id,)
            ).fetchone()
        if row:
            return Session(*row)
        return None

    def log_action(self, user_id: int, action: str) -> None:
        with self.connect() as conn:
            conn.execute("INSERT INTO stats(user_id, action) VALUES (?, ?)", (user_id, action))

    def summary(self) -> tuple[int, list[tuple[str, int]]]:
        with self.connect() as conn:
            users = conn.execute("SELECT COUNT(DISTINCT user_id) FROM sessions").fetchone()[0]
            top = conn.execute(
                "SELECT action, COUNT(*) c FROM stats GROUP BY action ORDER BY c DESC LIMIT 5"
            ).fetchall()
        return users, top
