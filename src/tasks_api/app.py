"""Tasks API with paginated task retrieval."""

from fastapi import FastAPI, Query

from .models import Task

app = FastAPI(title="Tasks API")
TASKS: list[Task] = [
    Task(id=i, title=f"Task {i}", completed=False) for i in range(1, 121)
]


def select_page(items: list[Task], page: int, size: int) -> list[Task]:
    if page < 1:
        return []
    start = (page - 1) * size
    return items[start : start + size]


@app.get("/tasks")
def list_tasks(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=50, ge=1, le=100),
) -> list[Task]:
    return select_page(TASKS, page, size)
