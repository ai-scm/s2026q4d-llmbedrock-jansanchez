"""Almacenamiento SQLite para conversaciones y mensajes."""
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import Iterator
from uuid import uuid4


class ChatStore:
    def __init__(self, database_path: str | Path | None = None):
        self._database_path = (
            Path(database_path)
            if database_path is not None
            else Path(__file__).resolve().parents[1] / "data" / "chats.sqlite3"
        )
        self._database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self._database_path, timeout=30)
        try:
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys = ON")
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS chats (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id TEXT NOT NULL REFERENCES chats(id) ON DELETE CASCADE,
                    role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_messages_chat_id
                    ON messages(chat_id, id);
                """
            )

    def list_chats(self) -> list[dict[str, str]]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT id, title, updated_at FROM chats ORDER BY updated_at DESC"
            ).fetchall()
        return [dict(row) for row in rows]

    def create_chat(self) -> str:
        chat_id = str(uuid4())
        timestamp = self._now()
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO chats (id, title, created_at, updated_at) "
                "VALUES (?, ?, ?, ?)",
                (chat_id, "Nueva conversación", timestamp, timestamp),
            )
        return chat_id

    def delete_chat(self, chat_id: str) -> None:
        with self._connect() as connection:
            connection.execute("DELETE FROM chats WHERE id = ?", (chat_id,))

    def get_messages(self, chat_id: str) -> list[dict[str, str]]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT role, content FROM messages WHERE chat_id = ? ORDER BY id",
                (chat_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def add_message(self, chat_id: str, role: str, content: str) -> None:
        timestamp = self._now()
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO messages (chat_id, role, content, created_at) "
                "VALUES (?, ?, ?, ?)",
                (chat_id, role, content, timestamp),
            )
            if role == "user":
                chat = connection.execute(
                    "SELECT title FROM chats WHERE id = ?", (chat_id,)
                ).fetchone()
                if chat is not None and chat["title"] == "Nueva conversación":
                    title = " ".join(content.split())
                    if len(title) > 60:
                        title = f"{title[:57].rstrip()}..."
                    if title:
                        connection.execute(
                            "UPDATE chats SET title = ? WHERE id = ?",
                            (title, chat_id),
                        )
            connection.execute(
                "UPDATE chats SET updated_at = ? WHERE id = ?",
                (timestamp, chat_id),
            )

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="microseconds")
