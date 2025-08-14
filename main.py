from __future__ import annotations
import re
from agent import Planner
from executor import Executor
from memory import Memory
from scheduler import TaskScheduler

HELP = """
Agentic AI Task Manager (Offline)
Commands:
  add <free text>            Add a task/reminder from natural language
  list                       Show open tasks
  done <id>                  Mark a task as done
  delete <id>                Delete a task
  export                     Export open tasks to .ics file
  refresh                    Rebuild reminder schedule
  help                       Show this help
  quit/exit                  Exit
Examples:
  add Remind me to water plants every morning at 7 AM
  add Pay electricity bill on Aug 30 at 6pm priority high
"""

def print_tasks(rows):
    if not rows:
        print("No tasks.")
        return
    print(f"{'ID':>3}  {'When':<22} {'Recurrence':<22} {'Pri':<5}  Title")
    print("-"*80)
    for (tid, title, desc, due_at, rec, pri, status) in rows:
        when = due_at or "—"
        rec_s = rec or "—"
        print(f"{tid:>3}  {when:<22} {rec_s:<22} {pri or 'normal':<5}  {title}")

def main():
    mem = Memory()
    ex = Executor(mem)
    planner = Planner()
    ts = TaskScheduler(mem)
    ts.start()

    print(HELP)
    while True:
        try:
            raw = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if not raw:
            continue

        if raw in {"quit", "exit"}:
            break
        if raw == "help":
            print(HELP); continue
        if raw == "list":
            print_tasks(mem.list_tasks('open')); continue
        if raw.startswith("done "):
            try:
                mem.mark_done(int(raw.split(maxsplit=1)[1]))
                print("Marked done."); ts.refresh_jobs()
            except Exception as e:
                print("Error:", e)
            continue
        if raw.startswith("delete "):
            try:
                mem.delete(int(raw.split(maxsplit=1)[1]))
                print("Deleted."); ts.refresh_jobs()
            except Exception as e:
                print("Error:", e)
            continue
        if raw == "export":
            path = ex.export_ics(); print("Exported:", path); continue
        if raw == "refresh":
            ts.refresh_jobs(); print("Scheduler refreshed."); continue

        # Default: treat input as an add command
        if raw.startswith("add "):
            user_text = raw[len("add "):]
        else:
            user_text = raw

        try:
            plan = planner.plan(user_text)
        except Exception as e:
            print("Planner error:", e)
            continue

        intent = (plan.intent or "").lower()
        if intent == "add_task":
            if not plan.title:
                plan.title = user_text[:80]
            tid = ex.add_task(plan.title, plan.description, plan.datetime, plan.recurrence, plan.priority)
            print(f"Task added (id={tid}).")
            ts.refresh_jobs()
        elif intent == "list_tasks":
            print_tasks(mem.list_tasks('open'))
        elif intent == "complete_task":
            m = re.search(r"(\d+)", user_text)
            if m: mem.mark_done(int(m.group(1))); print("Marked done."); ts.refresh_jobs()
            else: print("Specify a task id, e.g., 'done 3'.")
        elif intent == "delete_task":
            m = re.search(r"(\d+)", user_text)
            if m: mem.delete(int(m.group(1))); print("Deleted."); ts.refresh_jobs()
            else: print("Specify a task id, e.g., 'delete 3'.")
        elif intent == "export_ics":
            path = ex.export_ics(); print("Exported:", path)
        else:
            print("I couldn't understand that. Try 'add <your reminder>'.")

if __name__ == "__main__":
    main()
