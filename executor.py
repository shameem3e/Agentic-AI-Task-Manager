from __future__ import annotations
from datetime import datetime
from typing import Optional
from ics import Calendar, Event
from pathlib import Path
from nlp_utils import parse_datetime
from memory import Memory
from config import ICS_EXPORT_DIR

class Executor:
    def __init__(self, mem: Memory):
        self.mem = mem

    def add_task(self, title: str, description: Optional[str], dt_text: Optional[str], recurrence: Optional[str], priority: Optional[str]) -> int:
        due_iso = None
        if dt_text:
            dt = parse_datetime(dt_text)
            if dt:
                due_iso = dt.isoformat()
        task_id = self.mem.add_task(title, description, due_iso, recurrence, priority)
        return task_id

    def export_ics(self, path: Path | None = None) -> Path:
        tasks = self.mem.list_tasks(status='open')
        cal = Calendar()
        for (tid, title, desc, due_at, rec, pri, status) in tasks:
            if not due_at:
                continue
            e = Event()
            e.name = title
            if desc:
                e.description = desc
            e.begin = due_at
            cal.events.add(e)
        path = path or (ICS_EXPORT_DIR / f"tasks_{datetime.now().strftime('%Y%m%d_%H%M')}.ics")
        with open(path, 'w', encoding='utf-8') as f:
            f.writelines(cal)
        return path
