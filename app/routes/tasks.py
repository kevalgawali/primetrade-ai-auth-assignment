from fastapi import APIRouter, Depends
from app.schemas.task import TaskCreate, TaskUpdate
from app.middleware.auth import get_current_user
from app.services.task_service import (
    create_new_task,
    list_user_tasks,
    update_existing_task,
    delete_existing_task,
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("")
def create_task(body: TaskCreate, current_user: dict = Depends(get_current_user)):
    return create_new_task(body.title, body.description, current_user["user_id"])


@router.get("")
def get_tasks(current_user: dict = Depends(get_current_user)):
    return list_user_tasks(current_user["user_id"])


@router.put("/{task_id}")
def update_task(task_id: int, body: TaskUpdate, current_user: dict = Depends(get_current_user)):
    return update_existing_task(task_id, body.title, body.description, body.status, current_user)


@router.delete("/{task_id}")
def delete_task(task_id: int, current_user: dict = Depends(get_current_user)):
    delete_existing_task(task_id, current_user)
    return {"detail": "Task deleted"}
