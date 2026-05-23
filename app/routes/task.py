from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.dependencies.auth import get_current_user
from app.crud.task import (
    create_task as crud_create_task,
    get_tasks as crud_get_tasks,
    get_task as crud_get_task,
    update_task as crud_update_task,
    delete_task as crud_delete_task
)

router = APIRouter(prefix="/tasks", tags=["tasks"])

# 1. Create a new task
@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(
    task: TaskCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user.get("user_id")
    return await crud_create_task(db, task, user_id)

# 2. Get all tasks
@router.get("/", response_model=list[TaskResponse])
async def read_tasks(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user.get("user_id")
    tasks = await crud_get_tasks(db, user_id, skip, limit)
    if not tasks:
        raise HTTPException(status_code=404, detail="No tasks found")
    return tasks

# 3. Get a specific task by ID
@router.get("/{task_id}", response_model=TaskResponse)
async def read_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user.get("user_id")
    task = await crud_get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# 4. Update a task
@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task: TaskUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user.get("user_id")
    updated_task = await crud_update_task(db, task_id, task, user_id)
    if updated_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if updated_task == "forbidden":
        raise HTTPException(status_code=403, detail="Not your task!")
    return updated_task

# 5. Delete a task (soft delete)
@router.delete("/{task_id}", response_model=TaskResponse)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_id = current_user.get("user_id")
    deleted_task = await crud_delete_task(db, task_id, user_id)
    if deleted_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if deleted_task == "forbidden":
        raise HTTPException(status_code=403, detail="Not your task!")
    return deleted_task