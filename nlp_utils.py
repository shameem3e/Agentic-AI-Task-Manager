from __future__ import annotations
from datetime import datetime
import dateparser
from typing import Optional, Tuple
import re

def parse_datetime(text: str, tzinfo=None) -> Optional[datetime]:
    if not text:
        return None
    settings = {"RETURN_AS_TIMEZONE_AWARE": True, "PREFER_DATES_FROM": "future"}
    dt = dateparser.parse(text, settings=settings)
    if dt and tzinfo:
        return dt.astimezone(tzinfo)
    return dt

# Returns ("daily"/"weekly"/"monthly", info_dict) or None
def parse_recurrence(spec: str) -> Tuple[str, dict] | None:
    if not spec or spec.lower() == 'none':
        return None
    spec = spec.strip().lower()

    m = re.match(r"daily\s+(\d{1,2}:\d{2})", spec)
    if m:
        return ("daily", {"time": m.group(1)})

    m = re.match(r"every\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\s+(\d{1,2}:\d{2})", spec)
    if m:
        return ("weekly", {"weekday": m.group(1), "time": m.group(2)})

    m = re.match(r"monthly\s+day\s+(\d{1,2})\s+(\d{1,2}:\d{2})", spec)
    if m:
        return ("monthly", {"day": int(m.group(1)), "time": m.group(2)})

    return None
