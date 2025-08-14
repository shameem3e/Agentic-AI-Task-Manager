# 📚 Agentic AI Task Manager

An **offline, privacy-first, AI-powered task and schedule manager** that uses **Meta-Llama-3-8B-Instruct-Q4_K_M.gguf** with `llama-cpp-python`.  
No APIs, no internet required — works fully locally with a built-in planner, executor, and memory.

---

## 📌 Features
- 🧠 **Agentic AI** — Understands natural language and turns it into actionable tasks.
- 📅 **Local Scheduling** — Reminders and recurring tasks without cloud dependency.
- 💾 **Persistent Memory** — Stores all tasks in an SQLite database.
- 🔔 **Desktop Notifications** — Cross-platform reminders.
- 🛡 **Offline & Private** — Your data never leaves your machine.
- 🗂 **Extensible** — Easy to add new tools and integrations.

---

## 📂 Folder Structure
agentic_ai_task_manager/

│

├── main.py # Entry point

├── agent.py # Planner logic using Llama-3

├── executor.py # Executes tasks (scheduling, notifications)

├── memory.py # SQLite database operations

├── scheduler.py # Manages scheduled jobs

├── config.py # Settings for model & paths

├── requirements.txt # Python dependencies

└── models/

└── Meta-Llama-3-8B-Instruct-Q4_K_M.gguf


---

## ⚙️ Setup Guide

### **1️⃣ Install Prerequisites**
- **Python** (3.9–3.12) → [Download](https://www.python.org/downloads/)
  - Check `Add Python to PATH` during install
- **Visual Studio Build Tools** → [Download](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
  - Install **Desktop development with C++**
  - Include **MSVC compiler**, **Windows SDK**, **CMake**
- **CMake** (if not installed with VS Build Tools) → [Download](https://cmake.org/download/)
  - Add CMake to PATH
- **Model File**
  - Download **Meta-Llama-3-8B-Instruct-Q4_K_M.gguf** from [Hugging Face](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
  - Place it inside the `models/` folder.

---

### **2️⃣ Clone the Repository**
```bash
git clone https://github.com/yourusername/agentic-ai-task-manager.git
cd agentic-ai-task-manager
```

### **3️⃣ Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

```
### **4️⃣ Install dependencies**
```bash
pip install --upgrade pip
pip install -r requirements.txt

```

### **5️⃣ Run the project**
```bash
python main.py

```

### **💻 Command Reference**
```bash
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

> Enter your command here

```
### **✅ Example Output**
You type:
```bash
add remind me to pay wifi bill in 26th August 2025

```
Your computer:
```bash
Task added (id=1).

```
---
## 📜 Code Overview

This project is modular, fully offline, and built to manage tasks using natural language input. Each file’s purpose, libraries used, and reasoning are summarized below:

### **1. `main.py`**
- **Purpose:** CLI entry point. Handles user input, calls the planner, executor, and scheduler. Orchestrates the overall task manager workflow.  
- **Libraries Used:**  
  - `re` → To parse numeric IDs from commands (like done/delete).  
  - `agent`, `executor`, `memory`, `scheduler` → Core modules for planning, storing, executing, and scheduling tasks.  
- **Why:** Needed to handle CLI interactions and coordinate all components.

### **2. `config.py`**
- **Purpose:** Stores global settings for model path, database path, Llama parameters, notification preferences, and export directories.  
- **Libraries Used:**  
  - `pathlib` → For file and directory path management.  
- **Why:** Central configuration makes the project easy to modify without touching core logic.

### **3. `agent.py`**
- **Purpose:** LLM-based **planner**. Converts natural language instructions into structured task plans.  
- **Libraries Used:**  
  - `llama_cpp` → Runs Llama model offline for task planning.  
  - `pydantic` → Ensures structured JSON responses conform to the `Plan` schema.  
  - `json` → Parses JSON returned by the model.  
- **Why:** Required to convert natural language instructions into actionable task objects.

### **4. `executor.py`**
- **Purpose:** Handles task creation in SQLite and exports tasks to `.ics` calendar files.  
- **Libraries Used:**  
  - `ics` → Creates `.ics` files for calendar integration.  
  - `datetime` → Converts natural language dates into ISO format.  
  - `memory` → Interacts with the database.  
  - `nlp_utils` → Parses date and time strings.  
- **Why:** Needed to store tasks persistently and integrate with calendars.

### **5. `memory.py`**
- **Purpose:** Persistent **SQLite database** to store tasks and runs. Supports add, list, mark done, delete, and fetch upcoming tasks.  
- **Libraries Used:**  
  - `sqlite3` → Lightweight database engine for offline storage.  
  - `datetime` → Records creation and update timestamps.  
  - `pathlib` → Manages database file path.  
- **Why:** Ensures tasks are stored persistently and can be queried efficiently offline.

### **6. `scheduler.py`**
- **Purpose:** Background scheduler to trigger reminders at due time and handle recurring tasks.  
- **Libraries Used:**  
  - `apscheduler` → Schedule and trigger notifications based on time or recurrence.  
  - `datetime` → Handles task due times.  
  - `tzlocal` → Ensures local timezone awareness.  
  - `memory`, `nlp_utils`, `notifier` → Connects scheduled tasks with stored tasks, parses recurrence, and sends notifications.  
- **Why:** Needed to automate task reminders without manual intervention.

### **7. `notifier.py`**
- **Purpose:** Sends desktop notifications for due tasks.  
- **Libraries Used:**  
  - `plyer` → Cross-platform desktop notification support.  
- **Why:** Provides visible task alerts to the user.

### **8. `nlp_utils.py`**
- **Purpose:** Parses natural language date/time and recurrence specifications.  
- **Libraries Used:**  
  - `dateparser` → Converts human-readable dates into Python datetime objects.  
  - `datetime` → Standard datetime manipulation.  
  - `re` → Regex for parsing recurrence patterns.  
- **Why:** Allows the system to understand flexible natural language input for scheduling tasks.

### **9. `requirements.txt`**
- **Purpose:** Lists all Python dependencies for offline execution.  
- **Why:** Ensures reproducibility and easy installation of all necessary libraries.  

### **10. `models/Meta-Llama-3-8B-Instruct-Q4_K_M.gguf`**
- **Purpose:** Offline Llama model for natural language understanding and task planning.  
- **Why:** Core AI engine for interpreting user commands and generating structured plans.

---

## ❓ FAQ

**Q1: Is an internet connection required?**  
- No. Fully offline using Meta-Llama-3-8B-Instruct.  

**Q2: How do I add a task?**  
- Use `add <your task>` in the CLI, e.g.,  


**Q3: Can I mark tasks as done or delete them?**  
- Yes, using `done <id>` or `delete <id>` commands.  

**Q4: How do recurring tasks work?**  
- You can specify recurrence like `"daily 07:00"`, `"every monday 09:30"`, or `"monthly day 1 10:00"`.  

**Q5: How can I export tasks to a calendar?**  
- Use the `export` command to generate `.ics` files.  

**Q6: Can I run it on Windows/macOS/Linux?**  
- Yes, it’s cross-platform. Make sure you have Python 3.10+ and the required toolchain for `llama-cpp-python`.

---

## 🛠 Tech Stack

- **Python 3.10+** – Core language  
- **Offline LLM** – Meta-Llama-3-8B-Instruct-Q4_K_M.gguf via `llama-cpp-python`  
- **Database** – SQLite for persistent task storage  
- **Scheduler** – APScheduler for timed and recurring notifications  
- **Notifications** – `plyer` desktop notifications  
- **Date Parsing** – `dateparser`, `python-dateutil`  
- **Calendar Export** – `ics` for .ics files

---

## 🚀 Future Improvements

- Add **GUI interface** for non-technical users.  
- Add **voice input/output** for hands-free task management.  
- Implement **priority-based notifications** and snooze functionality.  
- Support **batch import/export** of tasks.  
- Add **task analytics** (completed tasks, overdue tasks, recurring stats).  
- Optimize Llama performance with **GPU offload** (CUDA/Metal/Vulkan).

---

## 👨‍💻 Author
[MD. Shameem Ahammed](https://sites.google.com/view/shameem3e)

Graduate Student | AI & ML Enthusiast

---



