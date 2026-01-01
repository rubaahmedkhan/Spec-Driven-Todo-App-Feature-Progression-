"""
Task management routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List
from datetime import datetime
from app.db.database import get_session
from app.models.task import Task
from app.schemas.task import CreateTaskInput, UpdateTaskInput, TaskResponse
from app.core.dependencies import verify_user_access


router = APIRouter(prefix="/api/{user_id_path}/tasks", tags=["Tasks"])


@router.get("", response_model=List[TaskResponse])
async def list_tasks(
    user_id_path: str,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Get all tasks for the authenticated user.
    """
    statement = select(Task).where(Task.user_id == verified_user_id)
    result = await session.execute(statement)
    tasks = result.scalars().all()
    return tasks


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id_path: str,
    task_data: CreateTaskInput,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Create a new task for the authenticated user.
    """
    new_task = Task(
        user_id=verified_user_id,
        title=task_data.title,
        description=task_data.description or "",
        completed=False
    )

    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)
    return new_task


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    user_id_path: str,
    task_id: str,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Get a specific task by ID.
    """
    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == verified_user_id
    )
    result = await session.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id_path: str,
    task_id: str,
    task_data: UpdateTaskInput,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Update a task's title and/or description.
    """
    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == verified_user_id
    )
    result = await session.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update fields if provided
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description

    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id_path: str,
    task_id: str,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Delete a task permanently.
    """
    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == verified_user_id
    )
    result = await session.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    await session.delete(task)
    await session.commit()
    return None


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id_path: str,
    task_id: str,
    verified_user_id: str = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session)
):
    """
    Toggle task completion status.
    """
    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == verified_user_id
    )
    result = await session.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Toggle completion
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
