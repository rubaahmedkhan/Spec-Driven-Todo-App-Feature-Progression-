"""
Recurrence pattern enumeration for recurring tasks.

Defines available recurrence frequencies: None, Daily, Weekly, Monthly.
"""

from enum import Enum


class Recurrence(Enum):
    """
    Recurrence pattern for tasks that repeat on a schedule.

    Values:
        NONE: Task does not repeat (default)
        DAILY: Task repeats every day (+1 day)
        WEEKLY: Task repeats every week (+7 days)
        MONTHLY: Task repeats every 30 days (fixed interval)
    """

    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
