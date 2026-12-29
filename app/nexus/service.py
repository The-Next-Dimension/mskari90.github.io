from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import json
import sqlite3
import uuid

from app.config import settings

DEPARTMENTS = {
    "music": ["song", "lyrics", "rap", "hook", "beat", "music", "vocal", "audio", "mix"],
    "software": ["app", "code", "bug", "api", "backend", "frontend", "deploy", "website", "database", "github"],
    "research": ["research", "investigate", "evidence", "source", "fact-check", "compare", "analyze"],
    "business": ["business", "income", "marketing", "customer", "pricing", "sales", "monetize", "revenue"],
    "creative": ["artwork", "design", "cover", "logo", "brand", "video", "visual", "image"],
    "learning": ["teach", "learn", "explain", "lesson", "study", "practice", "tutorial"],
    "personal": ["schedule", "organize", "remind", "plan my day", "personal", "calendar"],
    "security_qa": ["security", "privacy", "audit", "test", "verify", "quality", "risk", "review"],
}

DEPARTMENT_LABELS = {
    "music": "Music Director", "software": "Software Engineer",
    "research": "Research Analyst", "business": "Business Strategist",
    "creative": "Creative Director", "learning": "Education Specialist",
    "personal": "Personal Operations Assistant", "security_qa": "Security & Quality Assurance",
    "executive": "NEXUS Executive Coordinator",
}

def classify_task(task: str) -> tuple[str, list[str]]:
    normalized = task.casefold()
    scores = {name: sum(1 for term in terms if term in normalized) for name, terms in DEPARTMENTS.items()}
    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    if not ranked or ranked[0][1] == 0:
        return "executive", []
    primary = ranked[0][0]
    collaborators = [name for name, score in ranked[1:] if score > 0]
    return primary, collaborators

def build_plan(task: str, department: str, collaborators: list[str]) -> list[str]:
    plan = [
        "Clarify the desired outcome and acceptance criteria.",
        f"Assign primary responsibility to {DEPARTMENT_LABELS[department]}.",
    ]
    plan.extend(f"Request supporting work from {DEPARTMENT_LABELS[name]}." for name in collaborators)
    plan.extend([
        "Execute only actions permitted by available tools and approvals.",
        "Verify the deliverable against the requested outcome.",
        "Report completed work, evidence, blockers, and next steps.",
    ])
    return plan

def _connect() -> sqlite3.Connection:
    path = Path(settings.nexus_db_path)
    if str(path.parent) not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS nexus_tasks (
            id TEXT PRIMARY KEY,
            task TEXT NOT NULL,
            department TEXT NOT NULL,
            collaborators TEXT NOT NULL,
            status TEXT NOT NULL,
            plan TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    return connection

def create_task(task: str) -> dict:
    department, collaborators = classify_task(task)
    task_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    plan = build_plan(task, department, collaborators)
    record = {
        "id": task_id, "task": task, "department": department,
        "department_label": DEPARTMENT_LABELS[department],
        "collaborators": collaborators, "status": "queued",
        "plan": plan, "created_at": created_at,
        "execution_note": "Queued for a specialist. No autonomous agent execution is enabled in this first component.",
    }
    with _connect() as connection:
        connection.execute(
            "INSERT INTO nexus_tasks VALUES (?, ?, ?, ?, ?, ?, ?)",
            (task_id, task, department, json.dumps(collaborators), "queued", json.dumps(plan), created_at),
        )
    return record

def list_tasks(limit: int = 25) -> list[dict]:
    with _connect() as connection:
        rows = connection.execute(
            "SELECT id, task, department, collaborators, status, plan, created_at "
            "FROM nexus_tasks ORDER BY created_at DESC LIMIT ?", (limit,)
        ).fetchall()
    return [{
        "id": row["id"], "task": row["task"], "department": row["department"],
        "department_label": DEPARTMENT_LABELS.get(row["department"], row["department"]),
        "collaborators": json.loads(row["collaborators"]), "status": row["status"],
        "plan": json.loads(row["plan"]), "created_at": row["created_at"],
    } for row in rows]
