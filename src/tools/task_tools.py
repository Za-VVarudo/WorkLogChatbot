from typing import List
from langchain.tools import tool
from models.task import Task

@tool
def get_tasks() -> List[Task]:
    """Retrieve a list of tasks with their IDs, names, start times, due dates, and types."""

    tasks = [
        Task(
            task_id="TASK-1001",
            name="User authentication module",
            start_time="2025-01-02",
            due_date="2025-01-05",
            type="Create"
        ),
        Task(
            task_id="TASK-1002",
            name="Fix payment retry bug",
            start_time="2025-01-03",
            due_date="2025-01-06",
            type="Correct"
        ),
        Task(
            task_id="TASK-1003",
            name="Database index optimization",
            start_time="2025-01-04",
            due_date="2025-01-07",
            type="Update"
        ),
        Task(
            task_id="TASK-1004",
            name="Refactor API gateway",
            start_time="2025-01-05",
            due_date="2025-01-08",
            type="Update"
        ),
        Task(
            task_id="TASK-1005",
            name="Add email notification feature",
            start_time="2025-01-06",
            due_date="2025-01-09",
            type="Feature"
        ),
        Task(
            task_id="TASK-1006",
            name="Fix dashboard rendering issue",
            start_time="2025-01-07",
            due_date="2025-01-10",
            type="Correct"
        ),
        Task(
            task_id="TASK-1007",
            name="Improve caching strategy",
            start_time="2025-01-08",
            due_date="2025-01-11",
            type="Create"
        ),
        Task(
            task_id="TASK-1008",
            name="Clean up unused endpoints",
            start_time="2025-01-09",
            due_date="2025-01-12",
            type="Update"
        ),
        Task(
            task_id="TASK-1009",
            name="Implement role-based access",
            start_time="2025-01-10",
            due_date="2025-01-13",
            type="Create"
        ),
        Task(
            task_id="TASK-1010",
            name="Fix login timeout issue",
            start_time="2025-01-11",
            due_date="2025-01-14",
            type="Correct"
        ),
        Task(
            task_id="TASK-1011",
            name="Optimize report generation",
            start_time="2025-01-12",
            due_date="2025-01-15",
            type="Create"
        ),
        Task(
            task_id="TASK-1012",
            name="Update dependencies security patch",
            start_time="2025-01-13",
            due_date="2025-01-16",
            type="Update"
        ),
        Task(
            task_id="TASK-1013",
            name="Create analytics summary feature",
            start_time="2025-01-14",
            due_date="2025-01-17",
            type="Create"
        ),
        Task(
            task_id="TASK-1014",
            name="Fix CSV export error",
            start_time="2025-01-15",
            due_date="2025-01-18",
            type="Correct"
        ),
        Task(
            task_id="TASK-1015",
            name="Revise server resource allocation",
            start_time="2025-01-16",
            due_date="2025-01-19",
            type="Update"
        )
    ]
    return tasks