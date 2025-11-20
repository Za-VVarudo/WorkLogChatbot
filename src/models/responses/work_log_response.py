from pydantic import BaseModel, Field
from typing import List
from ..work_log import WorkLog

class WorkLogResponse(BaseModel):
    message: str = Field(..., description="LLM response message")
    work_logs: List[WorkLog] = Field(..., description="LLM structured response (list of WorkLog entries)")
