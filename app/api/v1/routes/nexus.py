import secrets

from fastapi import APIRouter, Header, HTTPException, Query, status

from app.config import settings
from app.nexus.schemas import TaskCreate, TaskList, TaskRecord
from app.nexus.service import create_task, list_tasks

router = APIRouter(prefix="/nexus", tags=["nexus"])

def require_nexus_key(x_nexus_key: str | None) -> None:
    expected = settings.nexus_api_key
    if not expected:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="NEXUS task API is locked. Configure NEXUS_API_KEY in the backend environment.",
        )
    if not x_nexus_key or not secrets.compare_digest(x_nexus_key, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Valid NEXUS API key required.")

@router.get("/status")
def nexus_status() -> dict[str, str]:
    return {"system": "NEXUS", "version": "1.0.0", "status": "ready", "mode": "task-routing-only"}

@router.post("/tasks", response_model=TaskRecord, status_code=status.HTTP_201_CREATED)
def submit_task(body: TaskCreate, x_nexus_key: str | None = Header(default=None)) -> dict:
    require_nexus_key(x_nexus_key)
    return create_task(body.task.strip())

@router.get("/tasks", response_model=TaskList)
def get_tasks(limit: int = Query(default=25, ge=1, le=100), x_nexus_key: str | None = Header(default=None)) -> dict:
    require_nexus_key(x_nexus_key)
    tasks = list_tasks(limit)
    return {"tasks": tasks, "count": len(tasks)}
