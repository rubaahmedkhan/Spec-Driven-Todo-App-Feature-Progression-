"""
Priority enumeration for task urgency classification.

Defines three priority levels for organizing tasks by importance.
"""

from enum import Enum


class Priority(Enum):
    """
    Enumeration of valid priority levels for tasks.

    Values:
        HIGH: Urgent or important tasks requiring immediate attention
        MEDIUM: Standard priority tasks (default)
        LOW: Tasks that can be deferred or are less critical
    """
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
