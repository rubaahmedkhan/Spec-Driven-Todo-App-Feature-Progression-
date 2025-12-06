"""
Task service for business logic and CRUD operations.

Manages in-memory task storage and provides methods for task manipulation.
"""

from typing import List, Tuple, Optional
from datetime import datetime, date
from src.models.task import Task
from src.models.priority import Priority
from src.models.recurrence import Recurrence


# Module-level state for in-memory storage
_tasks: List[Task] = []
_next_id: int = 1
_current_sort_order: Optional[Tuple[str, bool]] = None  # (field, reverse)


def validate_description(description: str) -> Tuple[bool, str]:
    """
    Validate task description.

    Args:
        description: Raw description string from user

    Returns:
        (is_valid, error_message)
        - (True, "") if valid
        - (False, "error message") if invalid
    """
    trimmed = description.strip()

    if len(trimmed) == 0:
        return (False, "Task description cannot be empty")

    if len(trimmed) > 500:
        return (False, f"Description must be 500 characters or less (you entered {len(trimmed)})")

    return (True, "")


def validate_priority(priority_input: str) -> Tuple[bool, str, Optional[Priority]]:
    """
    Validate and parse priority input.

    Args:
        priority_input: User input string

    Returns:
        (success: bool, error_message: str, priority: Priority | None)

    Examples:
        validate_priority("H") → (True, "", Priority.HIGH)
        validate_priority("medium") → (True, "", Priority.MEDIUM)
        validate_priority("urgent") → (False, "Invalid priority...", None)
    """
    priority_input = priority_input.strip().lower()

    priority_map = {
        'h': Priority.HIGH, 'high': Priority.HIGH,
        'm': Priority.MEDIUM, 'medium': Priority.MEDIUM,
        'l': Priority.LOW, 'low': Priority.LOW
    }

    if priority_input in priority_map:
        return (True, "", priority_map[priority_input])

    return (False, "Invalid priority. Please enter H (High), M (Medium), or L (Low).", None)


def validate_category(category_input: str) -> Tuple[bool, str, str]:
    """
    Validate and normalize category input.

    Args:
        category_input: User input string

    Returns:
        (success: bool, error_message: str, normalized_category: str)

    Examples:
        validate_category("Work") → (True, "", "Work")
        validate_category("  Personal  ") → (True, "", "Personal")
        validate_category("") → (False, "Category cannot be empty", "")
        validate_category("A"*25) → (False, "Category must be 20 characters or less...", "")
    """
    category = category_input.strip()

    if len(category) == 0:
        return (False, "Category cannot be empty", "")

    if len(category) > 20:
        return (False, f"Category must be 20 characters or less (you entered {len(category)})", "")

    return (True, "", category)


def validate_recurrence(recurrence_input: str) -> Tuple[bool, str, Optional[Recurrence]]:
    """
    Validate and parse recurrence input.

    Args:
        recurrence_input: User input string

    Returns:
        (success: bool, error_message: str, recurrence: Recurrence | None)

    Examples:
        validate_recurrence("None") → (True, "", Recurrence.NONE)
        validate_recurrence("N") → (True, "", Recurrence.NONE)
        validate_recurrence("Daily") → (True, "", Recurrence.DAILY)
        validate_recurrence("d") → (True, "", Recurrence.DAILY)
        validate_recurrence("yearly") → (False, "Invalid recurrence...", None)
    """
    recurrence_input = recurrence_input.strip().lower()

    recurrence_map = {
        'n': Recurrence.NONE, 'none': Recurrence.NONE,
        'd': Recurrence.DAILY, 'daily': Recurrence.DAILY,
        'w': Recurrence.WEEKLY, 'weekly': Recurrence.WEEKLY,
        'm': Recurrence.MONTHLY, 'monthly': Recurrence.MONTHLY
    }

    if recurrence_input in recurrence_map:
        return (True, "", recurrence_map[recurrence_input])

    return (False, "Invalid recurrence. Please enter: None (or N), Daily (or D), Weekly (or W), Monthly (or M)", None)


def validate_due_date(date_string: str) -> Tuple[bool, str, Optional[date]]:
    """
    Validate and parse date string in YYYY-MM-DD format.

    Args:
        date_string: User input date string

    Returns:
        (success: bool, error_message: str, parsed_date: date | None)
        - (True, "", date_object) if valid
        - (True, "", None) if empty string (optional field)
        - (False, error_message, None) if invalid format

    Examples:
        validate_due_date("2025-12-25") → (True, "", date(2025, 12, 25))
        validate_due_date("") → (True, "", None)
        validate_due_date("12/25/2025") → (False, "Invalid date format...", None)
    """
    trimmed = date_string.strip()

    # Empty string is valid (optional field)
    if not trimmed:
        return (True, "", None)

    try:
        parsed_date = datetime.strptime(trimmed, "%Y-%m-%d").date()
        return (True, "", parsed_date)
    except ValueError:
        return (False, "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)", None)


def add_task(description: str, priority: Optional[Priority] = None,
             category: Optional[str] = None,
             due_date: Optional[date] = None,
             recurrence_pattern: Optional[Recurrence] = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Add a new task.

    Args:
        description: Task description from user
        priority: Optional priority level (defaults to MEDIUM if None)
        category: Optional category (defaults to "General" if None)
        due_date: Optional due date (defaults to None if not provided)
        recurrence_pattern: Optional recurrence pattern (defaults to NONE if not provided)

    Returns:
        (success, message, task)
        - (True, success_message, Task) if added successfully
        - (False, error_message, None) if validation failed
    """
    global _next_id

    # Validate description
    is_valid, error_msg = validate_description(description)
    if not is_valid:
        return (False, error_msg, None)

    # Use defaults if not provided
    if priority is None:
        priority = Priority.MEDIUM
    if category is None:
        category = "General"
    if recurrence_pattern is None:
        recurrence_pattern = Recurrence.NONE

    # Create and store task
    task = Task(_next_id, description.strip(), priority, category, due_date, recurrence_pattern)
    _tasks.append(task)
    _next_id += 1

    return (True, f"Task added successfully! (ID: {task.id})", task)


def get_all_tasks() -> List[Task]:
    """
    Get all tasks in creation order.

    Returns:
        List of Task instances (oldest first)
    """
    return _tasks.copy()


def find_task_by_id(task_id: int) -> Optional[Task]:
    """
    Find a task by its ID.

    Args:
        task_id: The task ID to search for

    Returns:
        Task instance if found, None otherwise
    """
    for task in _tasks:
        if task.id == task_id:
            return task
    return None


def _generate_recurring_task(completed_task: Task) -> Optional[Task]:
    """
    Generate next instance of a recurring task.

    Args:
        completed_task: The task that was just completed

    Returns:
        New Task instance with updated due date, or None if not recurring

    Logic:
        - If recurrence_pattern is NONE, return None
        - Calculate next due date based on pattern and current due date
        - If no due date, use today + interval (FR-019)
        - Create new task with same description, priority, category, recurrence
    """
    from src.services import date_service

    if completed_task.recurrence_pattern == Recurrence.NONE:
        return None

    # Calculate next due date
    interval = date_service.get_recurrence_interval(completed_task.recurrence_pattern)

    if completed_task.due_date is not None:
        next_due_date = completed_task.due_date + interval
    else:
        # FR-019: If no due date, use completion date (today) + interval
        next_due_date = date.today() + interval

    # Create next instance with same attributes
    global _next_id
    next_task = Task(
        _next_id,
        completed_task.description,
        completed_task.priority,
        completed_task.category,
        next_due_date,
        completed_task.recurrence_pattern
    )
    _next_id += 1

    return next_task


def toggle_task_complete(task_id: int) -> Tuple[bool, str]:
    """
    Toggle task completion status.

    For recurring tasks: when marked complete, generates next instance automatically.

    Args:
        task_id: ID of task to toggle

    Returns:
        (success, message)
        - (True, success_message) if toggled
        - (False, error_message) if task not found

    Side Effects:
        - If marking complete and task is recurring, adds new task instance to _tasks
    """
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found")

    was_complete = task.is_complete
    task.toggle_complete()
    status = "complete" if task.is_complete else "incomplete"

    # If marking as complete and task is recurring, generate next instance
    if task.is_complete and not was_complete:
        next_task = _generate_recurring_task(task)
        if next_task is not None:
            _tasks.append(next_task)
            next_due_str = next_task.due_date.strftime('%Y-%m-%d') if next_task.due_date else "N/A"
            return (True, f'Task {task_id} marked as complete. Next instance created: Task {next_task.id} due {next_due_str}')

    return (True, f'Task {task_id} marked as {status}: "{task.description}"')


def update_task_description(task_id: int, new_description: str) -> Tuple[bool, str, Optional[str]]:
    """
    Update task description.

    Args:
        task_id: ID of task to update
        new_description: New description from user

    Returns:
        (success, message, old_description)
        - (True, success_message, old_desc) if updated
        - (False, error_message, None) if failed
    """
    # Validate new description
    is_valid, error_msg = validate_description(new_description)
    if not is_valid:
        return (False, f"{error_msg}\nTask {task_id} was not modified", None)

    # Find task
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found", None)

    # Update description
    old_description = task.description
    task.update_description(new_description.strip())
    return (True, f"Task {task_id} updated successfully", old_description)


def delete_task(task_id: int) -> Tuple[bool, str, Optional[Task]]:
    """
    Delete a task.

    Args:
        task_id: ID of task to delete

    Returns:
        (success, message, deleted_task)
        - (True, success_message, Task) if deleted
        - (False, error_message, None) if not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found", None)

    _tasks.remove(task)
    return (True, f'Task {task_id} deleted successfully: "{task.description}"', task)


def update_task_priority(task_id: int, new_priority: Priority) -> Tuple[bool, str, Optional[str]]:
    """
    Update task priority.

    Args:
        task_id: ID of task to update
        new_priority: New priority level (already validated)

    Returns:
        (success, message, old_priority_value)
        - (True, success_message, old_priority) if updated
        - (False, error_message, None) if task not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found", None)

    old_priority = task.priority.value
    task.update_priority(new_priority)
    return (True, f"Task {task_id} priority updated successfully", old_priority)


def update_task_category(task_id: int, new_category: str) -> Tuple[bool, str, Optional[str]]:
    """
    Update task category.

    Args:
        task_id: ID of task to update
        new_category: New category (already validated by service layer)

    Returns:
        (success, message, old_category)
        - (True, success_message, old_category) if updated
        - (False, error_message, None) if task not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found", None)

    old_category = task.category
    task.update_category(new_category)
    return (True, f"Task {task_id} category updated successfully", old_category)


def update_task_due_date(task_id: int, new_due_date: Optional[date]) -> Tuple[bool, str]:
    """
    Update or remove task's due date.

    Args:
        task_id: ID of task to update
        new_due_date: New due date or None to remove

    Returns:
        (success, message)
        - (True, success_message) if updated
        - (False, error_message) if task not found
    """
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task with ID {task_id} not found")

    task.due_date = new_due_date
    if new_due_date is None:
        return (True, f"Task {task_id} due date removed")
    else:
        return (True, f"Task {task_id} due date updated to {new_due_date.strftime('%Y-%m-%d')}")


def filter_tasks(status: Optional[str] = None,
                 priority: Optional[Priority] = None,
                 category: Optional[str] = None,
                 keyword: Optional[str] = None) -> List[Task]:
    """
    Filter tasks by multiple criteria with AND logic.

    Args:
        status: "complete", "incomplete", or None for all
        priority: Priority.HIGH, Priority.MEDIUM, Priority.LOW, or None for all
        category: Category name (case-insensitive), or None for all
        keyword: Search keyword (case-insensitive substring match), or None for no search

    Returns:
        List of tasks matching ALL specified criteria

    Examples:
        filter_tasks(status="incomplete") → all incomplete tasks
        filter_tasks(priority=Priority.HIGH, category="Work") → High priority Work tasks
        filter_tasks(keyword="meeting") → tasks with "meeting" in description
    """
    filtered = list(_tasks)

    # Filter by status
    if status == "complete":
        filtered = [t for t in filtered if t.is_complete]
    elif status == "incomplete":
        filtered = [t for t in filtered if not t.is_complete]

    # Filter by priority
    if priority is not None:
        filtered = [t for t in filtered if t.priority == priority]

    # Filter by category (case-insensitive)
    if category is not None:
        category_lower = category.lower()
        filtered = [t for t in filtered if t.category.lower() == category_lower]

    # Filter by keyword (case-insensitive substring match)
    if keyword is not None and keyword.strip():
        keyword_lower = keyword.strip().lower()
        filtered = [t for t in filtered if keyword_lower in t.description.lower()]

    # Apply sort if active
    if _current_sort_order is not None:
        filtered = _apply_sort(filtered, _current_sort_order[0], _current_sort_order[1])

    return filtered


def get_sorted_tasks() -> List[Task]:
    """
    Get all tasks with current sort order applied.

    Returns:
        List of tasks sorted by _current_sort_order, or creation order if no sort active
    """
    if _current_sort_order is None:
        return _tasks.copy()

    return _apply_sort(_tasks, _current_sort_order[0], _current_sort_order[1])


def set_sort_order(sort_field: str, reverse: bool) -> None:
    """
    Set the current sort order.

    Args:
        sort_field: "priority", "category", "created_at", or "description"
        reverse: True for descending, False for ascending
    """
    global _current_sort_order
    _current_sort_order = (sort_field, reverse)


def clear_sort_order() -> None:
    """Clear the current sort order, returning to default (creation order)."""
    global _current_sort_order
    _current_sort_order = None


def _apply_sort(tasks: List[Task], sort_field: str, reverse: bool) -> List[Task]:
    """
    Apply sort to a list of tasks.

    Args:
        tasks: List of tasks to sort
        sort_field: "priority", "category", "created_at", or "description"
        reverse: True for descending, False for ascending

    Returns:
        Sorted list of tasks
    """
    if sort_field == "priority":
        # Priority order: HIGH=0, MEDIUM=1, LOW=2
        priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
        return sorted(tasks, key=lambda t: priority_order[t.priority], reverse=reverse)
    elif sort_field == "category":
        return sorted(tasks, key=lambda t: t.category.lower(), reverse=reverse)
    elif sort_field == "created_at":
        return sorted(tasks, key=lambda t: t.created_at, reverse=reverse)
    elif sort_field == "description":
        return sorted(tasks, key=lambda t: t.description.lower(), reverse=reverse)
    else:
        return tasks
