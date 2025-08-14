from __future__ import annotations
import json
from typing import Any
from pydantic import BaseModel, Field
from llama_cpp import Llama
from config import MODEL_PATH, CONTEXT_WINDOW, N_GPU_LAYERS, N_THREADS, TEMPERATURE, TOP_P

class Plan(BaseModel):
    intent: str = Field(description="add_task|list_tasks|complete_task|delete_task|export_ics")
    title: str | None = None
    description: str | None = None
    datetime: str | None = None         # ISO or natural text
    recurrence: str | None = None       # 'daily 07:00', 'every monday 09:30', 'monthly day 1 10:00', 'none'
    priority: str | None = None         # low|normal|high

SYSTEM_PROMPT = (
    "You are a planning agent for an offline task manager.\n"
    "Extract a structured plan from the user's message in strict JSON.\n"
    "If the user asks to remind/schedule/add → intent=add_task.\n"
    "If the user asks to list → intent=list_tasks.\n"
    "If marks done → intent=complete_task.\n"
    "If deletes → intent=delete_task.\n"
    "If export calendar → intent=export_ics.\n"
    "Unknown time allowed: put natural text in 'datetime'.\n"
    "Recurrence examples: 'daily 07:00', 'every monday 09:30', 'monthly day 1 10:00', or 'none'.\n"
    "Output ONLY valid JSON with keys: intent, title, description, datetime, recurrence, priority.\n"
)

class Planner:
    def __init__(self):
        self.llm = Llama(
            model_path=str(MODEL_PATH),
            n_ctx=CONTEXT_WINDOW,
            n_gpu_layers=N_GPU_LAYERS,
            n_threads=N_THREADS,
            verbose=False,
        )

    def plan(self, user_message: str) -> Plan:
        prompt = (
            f"<|system|>\n{SYSTEM_PROMPT}\n<|end|>\n"
            f"<|user|>\n{user_message}\n<|end|>\n"
            f"<|assistant|>\n"
        )
        out = self.llm(
            prompt,
            max_tokens=512,
            temperature=TEMPERATURE,
            top_p=TOP_P,
            stop=["<|end|>", "</s>"]
        )
        text = out["choices"][0]["text"].strip()
        # Isolate JSON if model adds extra tokens
        first, last = text.find('{'), text.rfind('}')
        if first != -1 and last != -1 and last > first:
            text = text[first:last+1]
        data = json.loads(text)
        return Plan(**data)
