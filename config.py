from pathlib import Path

# === Paths ===
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "Meta-Llama-3-8B-Instruct-Q4_K_M.gguf"
DB_PATH = BASE_DIR / "agentic.db"
ICS_EXPORT_DIR = BASE_DIR / "exports"
ICS_EXPORT_DIR.mkdir(exist_ok=True)

# === LLM ===
CONTEXT_WINDOW = 4096
N_GPU_LAYERS = 0      # >0 if built with GPU offload
N_THREADS = 8         # adjust to CPU
TEMPERATURE = 0.2
TOP_P = 0.9

# === App ===
TIMEZONE = None       # None → auto-detect
NOTIFY_AHEAD_MIN = 0  # minutes before due time to notify
