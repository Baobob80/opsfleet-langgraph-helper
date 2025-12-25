from __future__ import annotations

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, NamedTuple


DB_PATH = Path(__file__).resolve().parents[2] / "data" / "db" / "memory.sqlite"


class MemoryItem(NamedTuple):
    ts: str
    mode: str
    question: str
    answer: str


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts TEXT NOT NULL,
                mode TEXT NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL
            )
            """
        )


def save_interaction(*, mode: str, question: str, answer: str) -> None:
    init_db()
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO interactions (ts, mode, question, answer)
            VALUES (?, ?, ?, ?)
            """,
            (datetime.utcnow().isoformat(), mode, question, answer),
        )


def search_interactions(query: str, limit: int = 3) -> List[MemoryItem]:
    init_db()
    with _connect() as conn:
        rows = conn.execute(
            """
            SELECT ts, mode, question, answer
            FROM interactions
            WHERE question LIKE ?
            ORDER BY ts DESC
            LIMIT ?
            """,
            (f"%{query}%", limit),
        ).fetchall()

    return [MemoryItem(*row) for row in rows]
