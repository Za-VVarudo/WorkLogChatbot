from pydantic import BaseModel, Field
from typing import Literal

class WorkLog(BaseModel):
    task_id: str = Field(..., description="Selected task ID")
    start_period: str = Field(..., description="Start time of work")
    end_period: str = Field(..., description="End time of work")
    working_time: float = Field(..., description="Hours worked")
    description: str = Field(..., description="Summary of the work done")
    work_type: Literal["Create", "Review", "Update", "Correct"]