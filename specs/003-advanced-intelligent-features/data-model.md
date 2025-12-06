# Data Model: Advanced Intelligent Features

**Feature**: Advanced Intelligent Features (Due Dates & Recurring Tasks)
**Branch**: 003-advanced-intelligent-features
**Date**: 2025-12-06

## Overview

This document defines the data structures and their relationships for implementing due dates and recurring tasks. The model extends existing entities while maintaining backward compatibility.

---

## Core Entities

### 1. Task (Extended)

**Location**: `src/models/task.py`

**Purpose**: Represents a todo item with optional due date and recurrence pattern

**Attributes**:

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes | Auto | Positive integer | Unique identifier (auto-assigned by service) |
| `description` | `str` | Yes | - | 1-500 chars | Task description |
| `is_complete` | `bool` | Yes | False | True/False | Completion status |
| `created_at` | `datetime` | Yes | now() | Valid datetime | Creation timestamp |
| `priority` | `Priority` | Yes | MEDIUM | HIGH/MEDIUM/LOW | Priority level (existing) |
| `category` | `str` | Yes | "General" | 1-20 chars | Category/tag (existing) |
| `due_date` | `Optional[date]` | No | None | Valid date or None | **NEW**: Optional due date |
| `recurrence_pattern` | `Recurrence` | Yes | NONE | See Recurrence enum | **NEW**: Recurrence pattern |

**Relationships**:
- Recurring tasks generate new Task instances (one-to-many temporal relationship)
- Each task is independent; completed recurring tasks spawn new tasks with same attributes

**State Transitions**:
```
New Task (is_complete=False)
  ↓
[User marks complete]
  ↓
Complete Task (is_complete=True)
  ↓
[If recurrence_pattern != NONE]
  ↓
Generate New Task (copy attributes except is_complete, calculate new due_date)
```

**Validation Rules** (enforced by service layer):
- `description`: Non-empty after trim, max 500 characters
- `priority`: Must be valid Priority enum value
- `category`: Non-empty after trim, max 20 characters
- `due_date`: If provided, must be valid date in YYYY-MM-DD format
- `recurrence_pattern`: Must be valid Recurrence enum value

**Example Instances**:
```python
# Task with due date, no recurrence
Task(
    id=1,
    description="Submit report",
    priority=Priority.HIGH,
    category="Work",
    due_date=date(2025, 12, 10),
    recurrence_pattern=Recurrence.NONE
)

# Recurring task with due date
Task(
    id=2,
    description="Daily standup",
    priority=Priority.MEDIUM,
    category="Work",
    due_date=date(2025, 12, 07),
    recurrence_pattern=Recurrence.DAILY
)

# Task without due date (backward compatible)
Task(
    id=3,
    description="Research project ideas",
    priority=Priority.LOW,
    category="Personal"
)
```

---

### 2. Recurrence (New Enum)

**Location**: `src/models/recurrence.py`

**Purpose**: Defines available recurrence patterns for tasks

**Values**:

| Enum Value | String Value | Interval | Description |
|------------|--------------|----------|-------------|
| `NONE` | "None" | N/A | No recurrence (default) |
| `DAILY` | "Daily" | +1 day | Task repeats every day |
| `WEEKLY` | "Weekly" | +7 days | Task repeats every week |
| `MONTHLY` | "Monthly" | +30 days | Task repeats every 30 days (not calendar month) |

**Usage**:
```python
from enum import Enum

class Recurrence(Enum):
    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
```

**Design Decisions**:
- String values ("Daily") are user-friendly for display
- NONE is default to maintain backward compatibility
- Monthly uses fixed 30-day interval (spec assumption #3)
- No complex patterns (every other week, etc.) per spec constraints

---

### 3. Priority (Existing, Unchanged)

**Location**: `src/models/priority.py`

**Purpose**: Defines task priority levels

**Values**: HIGH, MEDIUM, LOW

**Note**: No changes required; recurring tasks copy priority from original

---

## Derived Entities (Not Stored)

### 4. Due Status

**Purpose**: Calculated status indicator for tasks with due dates

**Type**: Computed string value (not stored in database)

**Calculation Logic**:
```python
def get_due_status(due_date: date, is_complete: bool) -> Optional[str]:
    """
    Calculate due date status indicator.

    Returns:
        - None if task is complete or has no due date
        - "OVERDUE" if past due and incomplete
        - "DUE TODAY" if due today and incomplete
        - "UPCOMING" if due within 3 days and incomplete
        - None if due date is more than 3 days away
    """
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
```

**Values**:

| Status | Condition | Display Priority |
|--------|-----------|------------------|
| `OVERDUE` | `due_date < today AND not is_complete` | High (red/warning) |
| `DUE TODAY` | `due_date == today AND not is_complete` | High (yellow/alert) |
| `UPCOMING` | `due_date - today <= 3 days AND not is_complete` | Medium (blue/info) |
| `None` | `is_complete OR due_date > 3 days away OR no due_date` | Normal |

---

## Data Relationships

### Task → Recurring Task Relationship

**Type**: Temporal One-to-Many (not stored as references)

**Description**:
- When a recurring task is marked complete, a new task instance is created
- New task copies: description, priority, category, recurrence_pattern
- New task gets: new ID, is_complete=False, created_at=now(), calculated due_date

**Diagram**:
```
Original Task (ID=1, recurrence=DAILY, due=2025-12-06)
  |
  | [Mark complete]
  ↓
New Task (ID=5, recurrence=DAILY, due=2025-12-07)
  |
  | [Mark complete]
  ↓
New Task (ID=9, recurrence=DAILY, due=2025-12-08)
  ...
```

**Implementation Note**:
- No foreign key relationships (in-memory storage)
- Each task is independent; no "parent-child" tracking
- Deleting a task doesn't affect other tasks

---

## Storage Schema (In-Memory)

**Data Structure**: Python list of Task objects

```python
_tasks: List[Task] = []
_next_id: int = 1
```

**Characteristics**:
- Linear storage in memory
- Sequential ID assignment
- No indexes (acceptable for Phase I scale: hundreds of tasks)
- Lost on application exit (Phase I constraint)

**Access Patterns**:
- Linear scan for filtering/searching: O(n)
- ID lookup: O(n) via linear search
- Add task: O(1) append operation
- Delete task: O(n) find + O(n) remove

---

## Validation Rules

### Due Date Validation

**Function**: `validate_due_date(date_string: str) -> Tuple[bool, str, Optional[date]]`

**Rules**:
1. Format must be YYYY-MM-DD (ISO 8601)
2. Must be a valid calendar date (no Feb 30, etc.)
3. Can be past, present, or future (no restrictions)
4. Optional field (empty string/None is valid)

**Returns**:
- `(True, "", date_object)` if valid
- `(False, "error message", None)` if invalid

**Error Messages**:
- "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)"
- Empty string returns `(True, "", None)` (optional field)

### Recurrence Pattern Validation

**Function**: `validate_recurrence(pattern_input: str) -> Tuple[bool, str, Recurrence]`

**Rules**:
1. Must match one of: "none", "daily", "weekly", "monthly" (case-insensitive)
2. Maps to corresponding Recurrence enum value

**Returns**:
- `(True, "", Recurrence.DAILY)` if valid
- `(False, "error message", Recurrence.NONE)` if invalid

**Error Messages**:
- "Invalid recurrence. Please enter: None, Daily, Weekly, or Monthly"

---

## Data Integrity Constraints

### Task Entity Constraints

1. **Unique IDs**: Enforced by auto-increment counter in service layer
2. **Non-null Required Fields**: Enforced by Python type system and validation
3. **Description Length**: 1-500 characters (validated before task creation)
4. **Category Length**: 1-20 characters (validated before task creation)

### Recurrence Constraints

1. **Recurring Task with No Due Date** (FR-019):
   - If task has recurrence but no initial due_date, first generated instance gets due_date based on completion date
   - Formula: `date.today() + interval` where interval matches recurrence pattern

2. **Completed Recurring Task**:
   - Original task remains in completed state
   - New task created with is_complete=False
   - Due date calculated from original due date (or completion date if no original due date)

---

## Example Data Flow

### Scenario: Create and Complete Daily Recurring Task

**Step 1: User creates recurring task**
```python
# User input: "Daily standup", "2025-12-06", "Daily"
add_task(
    description="Daily standup",
    due_date=date(2025, 12, 6),
    recurrence_pattern=Recurrence.DAILY
)
# Result: Task(id=1, description="Daily standup", due_date=2025-12-06,
#              recurrence_pattern=DAILY, is_complete=False)
```

**Step 2: User marks task complete on 2025-12-06**
```python
toggle_task_complete(task_id=1)
# Task 1: is_complete = True
# New Task 2 created: Task(id=2, description="Daily standup",
#                          due_date=2025-12-07, recurrence_pattern=DAILY,
#                          is_complete=False)
```

**Step 3: User marks task 2 complete on 2025-12-08 (missed a day)**
```python
toggle_task_complete(task_id=2)
# Task 2: is_complete = True
# New Task 3 created: Task(id=3, description="Daily standup",
#                          due_date=2025-12-08, recurrence_pattern=DAILY,
#                          is_complete=False)
# Note: Due date calculates from original due (12-07 + 1 day = 12-08),
#       not from completion date (12-08 + 1 day = 12-09)
```

**Step 4: Display tasks**
```
View all tasks:
[1] [M] [Work] [✓] Daily standup [DUE: 2025-12-06]
[2] [M] [Work] [✓] Daily standup [DUE: 2025-12-07]
[3] [M] [Work] [ ] Daily standup [DUE: 2025-12-08] [DUE TODAY] [Repeats: Daily]
```

---

## Migration Strategy

**Backward Compatibility**: New fields have default values, existing code continues to work

**Existing Tasks**:
- Tasks created before this feature have `due_date=None`, `recurrence_pattern=Recurrence.NONE`
- No migration needed (in-memory storage resets on restart)

**Future Phases**:
- Phase II (Database): Add columns with NULL default for due_date, default NONE for recurrence
- Phase III+: Consider storing recurrence metadata (task lineage, skip history)

---

## Summary

**Key Entities**:
1. **Task** (extended): +due_date, +recurrence_pattern fields
2. **Recurrence** (new): Enum with 4 values
3. **Due Status** (calculated): Not stored, computed at display time

**Design Principles**:
- ✅ Minimal changes to existing model
- ✅ Backward compatible (optional fields with defaults)
- ✅ Clean separation: models hold data, services contain logic
- ✅ Constitutional compliance: in-memory storage, standard library only

Ready to proceed to contract generation and quickstart documentation.
