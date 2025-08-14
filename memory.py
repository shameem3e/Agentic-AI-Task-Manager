from __future__ import annotations
import sqlite3
from pathlib import Path
from typing import List, Tuple, Any
from datetime import datetime
from config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_at TEXT,            -- ISO datetime or NULL
    recurrence TEXT,        -- spec string or NULL
    priority TEXT,          -- low|normal|high
    status TEXT DEFAULT 'open', -- open|done|deleted
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER,
    scheduled_for TEXT,
    executed_at TEXT,
    outcome TEXT
);
"""

class Memory:
    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = db_path
        self._ensure()

    def _ensure(self):
        with sqlite3.connect(self.db_path) as con:
            con.executescript(SCHEMA)

    def add_task(self, title: str, description: str|None, due_at: str|None, recurrence: str|None, priority: str|None) -> int:
        now = datetime.utcnow().isoformat()
        with sqlite3.connect(self.db_path) as con:
            cur = con.execute(
                "INSERT INTO tasks(title, description, due_at, recurrence, priority, status, created_at, updated_at) VALUES(?,?,?,?,?,'open',?,?)",
                (title, description, due_at, recurrence, (priority or 'normal'), now, now)
            )
            return cur.lastrowid

    def list_tasks(self, status: str = 'open') -> List[Tuple[Any, ...]]:
        with sqlite3.connect(self.db_path) as con:
            cur = con.execute("SELECT id, title, description, due_at, recurrence, priority, status FROM tasks WHERE status=? ORDER BY due_at IS NULL, due_at", (status,))
            return cur.fetchall()

    def mark_done(self, task_id: int):
        now = datetime.utcnow().isoformat()
        with sqlite3.connect(self.db_path) as con:
            con.execute("UPDATE tasks SET status='done', updated_at=? WHERE id=?", (now, task_id))

    def delete(self, task_id: int):
        now = datetime.utcnow().isoformat()
        with sqlite3.connect(self.db_path) as con:
            con.execute("UPDATE tasks SET status='deleted', updated_at=? WHERE id=?", (now, task_id))

    def upcoming_open(self):
        with sqlite3.connect(self.db_path) as con:
            cur = con.execute("SELECT id, title, description, due_at, recurrence, priority FROM tasks WHERE status='open'")
            return cur.fetchall()
