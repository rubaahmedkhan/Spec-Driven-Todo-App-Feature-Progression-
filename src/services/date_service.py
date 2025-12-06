"""
Date service for due date calculations and status determination.

Pure functions for date-related operations with no side effects.
"""

from datetime import date, timedelta
from typing import Optional, List
from src.models.recurrence import Recurrence


def get_due_status(due_date: Optional[date], is_complete: bool) -> Optional[str]:
    """
    Calculate status indicator for task with due date.

    Args:
        due_date: Task's due date or None
        is_complete: Task's completion status

    Returns:
        Status string or None:
        - "OVERDUE" if past due and incomplete
        - "DUE TODAY" if due today and incomplete
        - "UPCOMING" if due within 3 days and incomplete
        - None if complete, no due date, or >3 days away

    Examples:
        >>> get_due_status(date(2025, 12, 1), False)  # Assume today is 2025-12-06
        'OVERDUE'
        >>> get_due_status(date(2025, 12, 6), False)
        'DUE TODAY'
        >>> get_due_status(date(2025, 12, 8), False)
        'UPCOMING'
        >>> get_due_status(date(2025, 12, 15), False)
        None
        >>> get_due_status(date(2025, 12, 1), True)
        None
    """
    # Completed tasks or tasks without due dates show no status
    if is_complete or due_date is None:
        return None

    today = date.today()
    delta = (due_date - today).days

    if delta < 0:
        return "OVERDUE"
    elif delta == 0:
        return "DUE TODAY"
    elif delta <= 3:
        return "UPCOMING"
    return None


def get_recurrence_interval(pattern: Recurrence) -> timedelta:
    """
    Get timedelta for recurrence pattern.

    Args:
        pattern: Recurrence pattern

    Returns:
        timedelta to add to due date for next instance

    Examples:
        >>> get_recurrence_interval(Recurrence.DAILY)
        timedelta(days=1)
        >>> get_recurrence_interval(Recurrence.WEEKLY)
        timedelta(days=7)
        >>> get_recurrence_interval(Recurrence.MONTHLY)
        timedelta(days=30)
    """
    if pattern == Recurrence.DAILY:
        return timedelta(days=1)
    elif pattern == Recurrence.WEEKLY:
        return timedelta(days=7)
    elif pattern == Recurrence.MONTHLY:
        return timedelta(days=30)
    else:  # Recurrence.NONE
        return timedelta(days=0)


def get_startup_notification(tasks: List) -> Optional[str]:
    """
    Generate startup notification text for overdue/due-today tasks.

    Args:
        tasks: List of Task objects to scan

    Returns:
        Notification text or None if no overdue/due-today tasks

    Example:
        If 2 overdue and 1 due today task found:
        ==================================================
        !  TASK REMINDERS
          • 2 task(s) OVERDUE
          • 1 task(s) DUE TODAY
        ==================================================
    """
    today = date.today()
    overdue_count = 0
    due_today_count = 0

    for task in tasks:
        # Skip completed tasks or tasks without due dates
        if task.is_complete or task.due_date is None:
            continue

        delta = (task.due_date - today).days
        if delta < 0:
            overdue_count += 1
        elif delta == 0:
            due_today_count += 1

    # Only show notification if there are overdue or due-today tasks
    if overdue_count == 0 and due_today_count == 0:
        return None

    lines = [
        "",
        "=" * 50,
        "!  TASK REMINDERS"
    ]

    if overdue_count > 0:
        lines.append(f"  • {overdue_count} task(s) OVERDUE")
    if due_today_count > 0:
        lines.append(f"  • {due_today_count} task(s) DUE TODAY")

    lines.append("=" * 50)
    lines.append("")

    return "\n".join(lines)
