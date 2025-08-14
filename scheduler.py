from __future__ import annotations
from datetime import datetime
from tzlocal import get_localzone
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.date import DateTrigger
from apscheduler.triggers.cron import CronTrigger
from notifier import notify
from nlp_utils import parse_recurrence
from memory import Memory

WEEKDAYS = {
    'monday': 'mon', 'tuesday': 'tue', 'wednesday': 'wed',
    'thursday': 'thu', 'friday': 'fri', 'saturday': 'sat', 'sunday': 'sun'
}

class TaskScheduler:
    def __init__(self, mem: Memory):
        self.mem = mem
        self.sched = BackgroundScheduler(timezone=get_localzone())

    def start(self):
        self.sched.start()
        self.refresh_jobs()

    def refresh_jobs(self):
        for job in self.sched.get_jobs():
            self.sched.remove_job(job.id)

        now = datetime.now(get_localzone())
        for (tid, title, desc, due_at, rec, pri) in self.mem.upcoming_open():
            msg = desc or ""
            if due_at:
                try:
                    dt = datetime.fromisoformat(due_at)
                    if dt > now:
                        self.sched.add_job(
                            notify,
                            trigger=DateTrigger(run_date=dt),
                            args=[f"Reminder: {title}", msg],
                            id=f"task_once_{tid}",
                            replace_existing=True,
                        )
                except Exception:
                    pass

            parsed = parse_recurrence(rec) if rec else None
            if parsed:
                kind, info = parsed
                if kind == 'daily':
                    h, m = map(int, info['time'].split(':'))
                    self.sched.add_job(
                        notify,
                        trigger=CronTrigger(hour=h, minute=m),
                        args=[f"Daily: {title}", msg],
                        id=f"task_daily_{tid}",
                        replace_existing=True,
                    )
                elif kind == 'weekly':
                    h, m = map(int, info['time'].split(':'))
                    dow = WEEKDAYS[info['weekday']]
                    self.sched.add_job(
                        notify,
                        trigger=CronTrigger(day_of_week=dow, hour=h, minute=m),
                        args=[f"Weekly: {title}", msg],
                        id=f"task_weekly_{tid}",
                        replace_existing=True,
                    )
                elif kind == 'monthly':
                    h, m = map(int, info['time'].split(':'))
                    day = int(info['day'])
                    self.sched.add_job(
                        notify,
                        trigger=CronTrigger(day=day, hour=h, minute=m),
                        args=[f"Monthly: {title}", msg],
                        id=f"task_monthly_{tid}",
                        replace_existing=True,
                    )
