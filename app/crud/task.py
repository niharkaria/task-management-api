from sqlalchemy.ext.asyncio import AsyncSession
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from sqlalchemy import select

async def create_task(db: AsyncSession, task: TaskCreate, user_id: int):
    db_task = Task(
        title=task.title,
        description=task.description,
        owner_id=user_id
    )
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task


async def get_tasks(db: AsyncSession, user_id: int, skip: int = 0, limit: int = 10):
    result = await db.execute(
        select(Task)
        .where(Task.owner_id == user_id)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


async def get_task(db: AsyncSession, task_id: int):
    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )
    return result.scalar_one_or_none()

async def update_task(db: AsyncSession, task_id: int, task: TaskUpdate, user_id: int):
    db_task = await get_task(db, task_id)

    if db_task is None:
        return None
    
    if db_task.owner_id != user_id:
        return "forbidden"
    
     
    if task.title is not None:
        db_task.title = task.title
    if task.description is not None:
        db_task.description = task.description
    if task.status is not None:
        db_task.status = task.status

    await db.commit()
    await db.refresh(db_task)
    return db_task

async def delete_task(db: AsyncSession, task_id: int, user_id: int):
    db_task = await get_task(db, task_id)

    if db_task is None:
        return None

    if db_task.owner_id != user_id:
        return "forbidden"

    db_task.is_active = False
    await db.commit()
    return db_task