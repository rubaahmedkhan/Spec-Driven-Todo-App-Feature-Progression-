# Task Service Contract: Advanced Features

**Feature**: Advanced Intelligent Features
**Service**: `src/services/task_service.py` (extended)
**Date**: 2025-12-06

## Overview

This contract defines the extended API for task service operations supporting due dates and recurring tasks. All functions maintain backward compatibility with existing task service interface.

---

## Extended Functions

### 1. add_task (Extended)

**Purpose**: Create new task with optional due date and recurrence pattern

**Signature**:
```python
def add_task(
    description: str,
    priority: Optional[Priority] = None,
    category: Optional[str] = None,
    due_date: Optional[date] = None,
    recurrence_pattern: Optional[Recurrence] = None
) -> Tuple[bool, str, Optional[Task]]
```

**Parameters**:
- `description` (str): Task description (1-500 chars, existing validation)
- `priority` (Optional[Priority]): Priority level, defaults to MEDIUM
- `category` (Optional[str]): Category (1-20 chars), defaults to "General"
- `due_date` (Optional[date]): **NEW** - Due date, defaults to None (no due date)
- `recurrence_pattern` (Optional[Recurrence]): **NEW** - Recurrence pattern, defaults to Recurrence.NONE

**Returns**:
- `Tuple[bool, str, Optional[Task]]`
  - `(True, success_message, Task)` if added successfully
  - `(False, error_message, None)` if validation failed

**Success Response**:
```python
(True, "Task added successfully! (ID: 5)", Task(...))
```

**Error Responses**:
```python
(False, "Task description cannot be empty", None)
(False, "Description must be 500 characters or less (you entered 650)", None)
```

**Backward Compatibility**: YES
- Existing calls without due_date/recurrence_pattern continue to work
- Example: `add_task("Buy milk")` creates task with due_date=None, recurrence=NONE

---

### 2. toggle_task_complete (Extended)

**Purpose**: Toggle task completion status and generate recurring task instance if applicable

**Signature**:
```python
def toggle_task_complete(task_id: int) -> Tuple[bool, str]
```

**Parameters**:
- `task_id` (int): ID of task to toggle

**Returns**:
- `Tuple[bool, str]`
  - `(True, success_message)` if toggled successfully
  - `(False, error_message)` if task not found

**Success Responses**:

*Non-recurring task*:
```python
(True, 'Task 5 marked as complete: "Buy milk"')
(True, 'Task 5 marked as incomplete: "Buy milk"')
```

*Recurring task*:
```python
(True, 'Task 7 marked as complete. Next instance created: Task 12 due 2025-12-08')
```

**Error Response**:
```python
(False, "Task with ID 999 not found")
```

**Behavior Changes**:
- **NEW**: If marking complete AND task has recurrence_pattern != NONE, automatically creates new task instance
- **NEW**: New task gets calculated due_date based on recurrence interval
- Existing non-recurring tasks behave identically to before

**Backward Compatibility**: YES
- Tasks without recurrence behave exactly as before
- Only tasks with recurrence_pattern trigger new behavior

---

### 3. update_task_description (Existing, Unchanged)

**Signature**:
```python
def update_task_description(task_id: int, new_description: str) -> Tuple[bool, str, Optional[str]]
```

**Note**: No changes required. Due date and recurrence updated via separate functions.

---

## New Functions

### 4. validate_due_date (New)

**Purpose**: Validate and parse date string in YYYY-MM-DD format

**Signature**:
```python
def validate_due_date(date_string: str) -> Tuple[bool, str, Optional[date]]
```

**Parameters**:
- `date_string` (str): User input date string (e.g., "2025-12-25" or "")

**Returns**:
- `Tuple[bool, str, Optional[date]]`
  - `(True, "", date_object)` if valid
  - `(True, "", None)` if empty string (optional field)
  - `(False, error_message, None)` if invalid format

**Success Responses**:
```python
validate_due_date("2025-12-25") → (True, "", date(2025, 12, 25))
validate_due_date("") → (True, "", None)
validate_due_date("   ") → (True, "", None)  # Whitespace treated as empty
```

**Error Responses**:
```python
validate_due_date("12/25/2025") → (False, "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)", None)
validate_due_date("2025-02-30") → (False, "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)", None)
validate_due_date("abc") → (False, "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)", None)
```

**Implementation**:
```python
from datetime import datetime, date

def validate_due_date(date_string: str) -> Tuple[bool, str, Optional[date]]:
    trimmed = date_string.strip()

    # Empty string is valid (optional field)
    if not trimmed:
        return (True, "", None)

    try:
        parsed_date = datetime.strptime(trimmed, "%Y-%m-%d").date()
        return (True, "", parsed_date)
    except ValueError:
        return (False, "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)", None)
```

---

### 5. validate_recurrence (New)

**Purpose**: Validate and parse recurrence pattern input

**Signature**:
```python
def validate_recurrence(pattern_input: str) -> Tuple[bool, str, Recurrence]
```

**Parameters**:
- `pattern_input` (str): User input (e.g., "daily", "D", "weekly", "none", "")

**Returns**:
- `Tuple[bool, str, Recurrence]`
  - `(True, "", Recurrence_value)` if valid
  - `(False, error_message, Recurrence.NONE)` if invalid

**Success Responses**:
```python
validate_recurrence("daily") → (True, "", Recurrence.DAILY)
validate_recurrence("Daily") → (True, "", Recurrence.DAILY)
validate_recurrence("d") → (True, "", Recurrence.DAILY)
validate_recurrence("weekly") → (True, "", Recurrence.WEEKLY)
validate_recurrence("w") → (True, "", Recurrence.WEEKLY)
validate_recurrence("monthly") → (True, "", Recurrence.MONTHLY)
validate_recurrence("m") → (True, "", Recurrence.MONTHLY)
validate_recurrence("none") → (True, "", Recurrence.NONE)
validate_recurrence("") → (True, "", Recurrence.NONE)  # Default
```

**Error Response**:
```python
validate_recurrence("yearly") → (False, "Invalid recurrence. Please enter: None (or N), Daily (or D), Weekly (or W), Monthly (or M)", Recurrence.NONE)
```

**Implementation**:
```python
def validate_recurrence(pattern_input: str) -> Tuple[bool, str, Recurrence]:
    trimmed = pattern_input.strip().lower()

    recurrence_map = {
        '': Recurrence.NONE,
        'none': Recurrence.NONE, 'n': Recurrence.NONE,
        'daily': Recurrence.DAILY, 'd': Recurrence.DAILY,
        'weekly': Recurrence.WEEKLY, 'w': Recurrence.WEEKLY,
        'monthly': Recurrence.MONTHLY, 'm': Recurrence.MONTHLY
    }

    if trimmed in recurrence_map:
        return (True, "", recurrence_map[trimmed])

    return (False, "Invalid recurrence. Please enter: None (or N), Daily (or D), Weekly (or W), Monthly (or M)", Recurrence.NONE)
```

---

### 6. update_task_due_date (New)

**Purpose**: Update or remove task's due date

**Signature**:
```python
def update_task_due_date(task_id: int, new_due_date: Optional[date]) -> Tuple[bool, str]
```

**Parameters**:
- `task_id` (int): ID of task to update
- `new_due_date` (Optional[date]): New due date or None to remove

**Returns**:
- `Tuple[bool, str]`
  - `(True, success_message)` if updated
  - `(False, error_message)` if task not found

**Success Responses**:
```python
(True, "Task 5 due date updated to 2025-12-25")
(True, "Task 5 due date removed")
```

**Error Response**:
```python
(False, "Task with ID 999 not found")
```

---

### 7. update_task_recurrence (New)

**Purpose**: Update task's recurrence pattern

**Signature**:
```python
def update_task_recurrence(task_id: int, new_pattern: Recurrence) -> Tuple[bool, str]
```

**Parameters**:
- `task_id` (int): ID of task to update
- `new_pattern` (Recurrence): New recurrence pattern

**Returns**:
- `Tuple[bool, str]`
  - `(True, success_message)` if updated
  - `(False, error_message)` if task not found

**Success Responses**:
```python
(True, "Task 5 recurrence updated to Daily")
(True, "Task 5 recurrence removed")
```

**Error Response**:
```python
(False, "Task with ID 999 not found")
```

---

### 8. _generate_recurring_task (Internal Helper, New)

**Purpose**: Generate new task instance from recurring task template

**Signature**:
```python
def _generate_recurring_task(template: Task) -> Task
```

**Parameters**:
- `template` (Task): Completed recurring task to use as template

**Returns**:
- `Task`: New task instance with copied attributes and calculated due date

**Behavior**:
- Copies: description, priority, category, recurrence_pattern
- Generates: new id (auto-increment), is_complete=False, created_at=now()
- Calculates: due_date based on recurrence pattern and template due_date

**Due Date Calculation**:
```python
if template.due_date is None:
    # No original due date: use completion date + interval
    next_due = date.today() + get_recurrence_interval(template.recurrence_pattern)
else:
    # Has due date: calculate from original due date
    next_due = template.due_date + get_recurrence_interval(template.recurrence_pattern)
```

**Recurrence Intervals**:
- `Recurrence.DAILY` → timedelta(days=1)
- `Recurrence.WEEKLY` → timedelta(days=7)
- `Recurrence.MONTHLY` → timedelta(days=30)

---

## Date Service Contract

### New Module: `src/services/date_service.py`

Pure functions for date-related calculations (no state, no side effects).

---

### 9. get_due_status (New)

**Purpose**: Calculate status indicator for task with due date

**Signature**:
```python
def get_due_status(due_date: Optional[date], is_complete: bool) -> Optional[str]
```

**Parameters**:
- `due_date` (Optional[date]): Task's due date or None
- `is_complete` (bool): Task's completion status

**Returns**:
- `Optional[str]`: Status string or None
  - `"OVERDUE"` if past due and incomplete
  - `"DUE TODAY"` if due today and incomplete
  - `"UPCOMING"` if due within 3 days and incomplete
  - `None` if complete, no due date, or >3 days away

**Examples**:
```python
# Assume today is 2025-12-06
get_due_status(date(2025, 12, 1), False) → "OVERDUE"
get_due_status(date(2025, 12, 6), False) → "DUE TODAY"
get_due_status(date(2025, 12, 8), False) → "UPCOMING"
get_due_status(date(2025, 12, 15), False) → None
get_due_status(date(2025, 12, 1), True) → None  # Completed tasks show no status
get_due_status(None, False) → None  # No due date
```

---

### 10. get_recurrence_interval (New)

**Purpose**: Get timedelta for recurrence pattern

**Signature**:
```python
def get_recurrence_interval(pattern: Recurrence) -> timedelta
```

**Parameters**:
- `pattern` (Recurrence): Recurrence pattern

**Returns**:
- `timedelta`: Interval to add to due date

**Examples**:
```python
get_recurrence_interval(Recurrence.DAILY) → timedelta(days=1)
get_recurrence_interval(Recurrence.WEEKLY) → timedelta(days=7)
get_recurrence_interval(Recurrence.MONTHLY) → timedelta(days=30)
get_recurrence_interval(Recurrence.NONE) → timedelta(days=0)
```

---

### 11. get_startup_notification (New)

**Purpose**: Generate startup notification text for overdue/due-today tasks

**Signature**:
```python
def get_startup_notification(tasks: List[Task]) -> Optional[str]
```

**Parameters**:
- `tasks` (List[Task]): All tasks to scan

**Returns**:
- `Optional[str]`: Notification text or None if no overdue/due-today tasks

**Examples**:
```python
# If 2 overdue and 1 due today task found:
get_startup_notification(tasks) →
"""
==================================================
⚠️  TASK REMINDERS
  • 2 task(s) OVERDUE
  • 1 task(s) DUE TODAY
==================================================
"""

# If no overdue or due-today tasks:
get_startup_notification(tasks) → None
```

---

## Contract Summary

### Extended Functions (Backward Compatible)
1. `add_task()` - Added optional due_date and recurrence_pattern parameters
2. `toggle_task_complete()` - Added recurring task generation logic

### New Validation Functions
3. `validate_due_date()` - Parse and validate YYYY-MM-DD dates
4. `validate_recurrence()` - Parse and validate recurrence patterns

### New Update Functions
5. `update_task_due_date()` - Update/remove task due date
6. `update_task_recurrence()` - Update task recurrence pattern

### Internal Helpers
7. `_generate_recurring_task()` - Generate new task from recurring template

### Date Service Functions (New Module)
8. `get_due_status()` - Calculate status indicator
9. `get_recurrence_interval()` - Get timedelta for pattern
10. `get_startup_notification()` - Generate notification text

---

## Error Handling

**Validation Errors**: Return `(False, error_message, None)` - never raise exceptions
**Not Found Errors**: Return `(False, "Task with ID X not found")` - consistent message format
**Success Messages**: Clear, actionable feedback for user

**Principles**:
- Fail gracefully, never crash
- Return structured tuples for consistent error handling
- User-friendly error messages with examples
- Validation at service layer, not model layer
