"""
Task management routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List, Optional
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
    session: AsyncSession = Depends(get_session),
    # Filter parameters
    search: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    completed: Optional[bool] = None,
    due_status: Optional[str] = None,  # overdue, today, upcoming, none
    # Sort parameters
    sort_by: str = "created_at",  # priority, due_date, created_at, category
    sort_order: str = "desc"  # asc, desc
):
    """
    Get all tasks for the authenticated user with optional filtering and sorting.

    Filters:
    - search: Search in title and description
    - priority: Filter by priority (low, medium, high)
    - category: Filter by category
    - completed: Filter by completion status
    - due_status: Filter by due date status (overdue, today, upcoming, none)

    Sort:
    - sort_by: Field to sort by (priority, due_date, created_at, category)
    - sort_order: Sort direction (asc, desc)
    """
    from app.models.task import PriorityEnum
    from datetime import date, timedelta

    # Build base query
    statement = select(Task).where(Task.user_id == verified_user_id)

    # Apply filters
    if search:
        search_pattern = f"%{search}%"
        statement = statement.where(
            (Task.title.like(search_pattern)) | (Task.description.like(search_pattern))
        )

    if priority:
        try:
            priority_enum = PriorityEnum(priority.lower())
            statement = statement.where(Task.priority == priority_enum)
        except ValueError:
            pass  # Invalid priority value, ignore

    if category:
        statement = statement.where(Task.category == category)

    if completed is not None:
        statement = statement.where(Task.completed == completed)

    if due_status:
        today = date.today()
        if due_status == "overdue":
            statement = statement.where(Task.due_date < today, Task.completed == False)
        elif due_status == "today":
            statement = statement.where(Task.due_date == today)
        elif due_status == "upcoming":
            upcoming_date = today + timedelta(days=3)
            statement = statement.where(Task.due_date > today, Task.due_date <= upcoming_date)
        elif due_status == "none":
            statement = statement.where(Task.due_date == None)

    # Apply sorting
    sort_column = Task.created_at  # default
    if sort_by == "priority":
        sort_column = Task.priority
    elif sort_by == "due_date":
        sort_column = Task.due_date
    elif sort_by == "category":
        sort_column = Task.category
    elif sort_by == "created_at":
        sort_column = Task.created_at

    if sort_order.lower() == "asc":
        statement = statement.order_by(sort_column.asc())
    else:
        statement = statement.order_by(sort_column.desc())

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
    from app.models.task import PriorityEnum

    new_task = Task(
        user_id=verified_user_id,
        title=task_data.title,
        description=task_data.description or "",
        priority=task_data.priority or PriorityEnum.MEDIUM,
        category=task_data.category or "General",
        due_date=task_data.due_date,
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
    Update a task's fields (title, description, priority, category, due_date).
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
    if task_data.priority is not None:
        task.priority = task_data.priority
    if task_data.category is not None:
        task.category = task_data.category
    if task_data.due_date is not None:
        task.due_date = task_data.due_date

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
