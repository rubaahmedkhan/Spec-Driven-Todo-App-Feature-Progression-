"""
Task model for todo application.

Represents a single todo item with unique ID, description, completion status, timestamp,
priority level, category, optional due date, and optional recurrence pattern.
"""

from datetime import datetime, date
from typing import Optional
from src.models.priority import Priority
from src.models.recurrence import Recurrence
from src.services import date_service


class Task:
    """
    Represents a todo task with unique ID, description, completion status, timestamp,
    priority level, category, optional due date, and optional recurrence pattern.

    Attributes:
        id (int): Unique identifier (auto-assigned, positive integer)
        description (str): Task description (1-500 characters)
        is_complete (bool): Completion status (False=incomplete, True=complete)
        created_at (datetime): Creation timestamp (for ordering)
        priority (Priority): Priority level (High, Medium, or Low)
        category (str): Category/tag (1-20 characters)
        due_date (Optional[date]): Optional due date for the task
        recurrence_pattern (Recurrence): Recurrence pattern (defaults to NONE)
    """

    def __init__(self, task_id: int, description: str,
                 priority: Priority = Priority.MEDIUM,
                 category: str = "General",
                 due_date: Optional[date] = None,
                 recurrence_pattern: Recurrence = Recurrence.NONE):
        """
        Initialize a new Task instance.

        Args:
            task_id: Unique identifier assigned by service layer
            description: Task description (already validated)
            priority: Priority level (defaults to MEDIUM)
            category: Category/tag (defaults to "General")
            due_date: Optional due date for the task (defaults to None)
            recurrence_pattern: Recurrence pattern (defaults to Recurrence.NONE)
        """
        self.id = task_id
        self.description = description
        self.is_complete = False
        self.created_at = datetime.now()
        self.priority = priority
        self.category = category
        self.due_date = due_date
        self.recurrence_pattern = recurrence_pattern

    def toggle_complete(self) -> None:
        """Toggle completion status between True and False."""
        self.is_complete = not self.is_complete

    def update_description(self, new_description: str) -> None:
        """
        Update task description.

        Args:
            new_description: New description (already validated by service layer)
        """
        self.description = new_description

    def update_priority(self, new_priority: Priority) -> None:
        """
        Update task priority.

        Args:
            new_priority: New priority level (already validated)
        """
        self.priority = new_priority

    def update_category(self, new_category: str) -> None:
        """
        Update task category.

        Args:
            new_category: New category (already validated by service layer)
        """
        self.category = new_category

    def __str__(self) -> str:
        """
        String representation for display with priority, category, due date, status, and recurrence.

        Returns:
            Formatted string: "[id] [priority] [category] [status] description [DUE: date] [STATUS] [Repeats: pattern]"
            Example: "[1] [H] [Work] [ ] Complete report [DUE: 2025-12-15] [OVERDUE] [Repeats: Weekly]"

        Truncation:
            - Category: First 8 characters if longer
            - Description: First 45 characters if longer

        Status Indicators (for incomplete tasks only):
            - [OVERDUE]: Past due date
            - [DUE TODAY]: Due today
            - [UPCOMING]: Due within 3 days

        Recurrence Display:
            - Only shown if recurrence_pattern is not NONE
            - Format: [Repeats: Daily/Weekly/Monthly]
        """
        status = "X" if self.is_complete else " "
        priority_indicator = self.priority.value[0]  # H, M, or L
        category_display = self.category[:8]

        description_display = self.description
        if len(description_display) > 45:
            description_display = description_display[:45] + "..."

        base_str = f"[{self.id}] [{priority_indicator}] [{category_display}] [{status}] {description_display}"

        # Add due date if present
        if self.due_date is not None:
            base_str += f" [DUE: {self.due_date.strftime('%Y-%m-%d')}]"

            # Add status indicator for incomplete tasks (FR-011: completed tasks don't show overdue)
            due_status = date_service.get_due_status(self.due_date, self.is_complete)
            if due_status is not None:
                base_str += f" [{due_status}]"

        # Add recurrence pattern if not NONE
        if self.recurrence_pattern != Recurrence.NONE:
            base_str += f" [Repeats: {self.recurrence_pattern.value}]"

        return base_str
