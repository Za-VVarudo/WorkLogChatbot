from pydantic import BaseModel, Field

class Task(BaseModel):
    task_id: str = Field(..., description="Unique identifier for the task")
    name: str = Field(..., description="Short task title or summary")
    start_time: str = Field(..., description="Task start time (YYYY-MM-DD or ISO datetime)")
    due_date: str = Field(..., description="Task due date (YYYY-MM-DD or ISO datetime)")
    type: str = Field(..., description="Task category or type (e.g., Feature, Bug, Chore)")