from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    task: str = Field(min_length=3, max_length=3000)

class TaskRecord(BaseModel):
    id: str
    task: str
    department: str
    department_label: str
    collaborators: list[str]
    status: str
    plan: list[str]
    created_at: str
    execution_note: str | None = None

class TaskList(BaseModel):
    tasks: list[dict]
    count: int
