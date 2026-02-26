from fastapi import HTTPException
from app.db.crud import (
    create_task,
    get_tasks_by_user,
    get_task_by_id,
    update_task,
    delete_task,
)


def create_new_task(title: str, description: str, user_id: int) -> dict:
    return create_task(title, description, user_id)


def list_user_tasks(user_id: int) -> list[dict]:
    return get_tasks_by_user(user_id)


def update_existing_task(task_id: int, title: str, description: str, status: str, current_user: dict) -> dict:
    task = get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task["user_id"] != current_user["user_id"] and current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorised")
    if status not in ("pending", "completed"):
        raise HTTPException(status_code=400, detail="Status must be 'pending' or 'completed'")
    return update_task(task_id, title, description, status)


def delete_existing_task(task_id: int, current_user: dict) -> None:
    task = get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task["user_id"] != current_user["user_id"] and current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorised")
    delete_task(task_id)
