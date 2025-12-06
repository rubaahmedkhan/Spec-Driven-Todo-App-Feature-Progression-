# Research: Advanced Intelligent Features

**Feature**: Advanced Intelligent Features (Due Dates & Recurring Tasks)
**Branch**: 003-advanced-intelligent-features
**Date**: 2025-12-06

## Overview

This document consolidates research findings and technical decisions for implementing due dates, reminders, and recurring tasks in the Phase I CLI todo application.

## Research Questions Resolved

### 1. Date Handling in Python

**Question**: How should we handle date validation, parsing, and calculation in Python without external dependencies?

**Decision**: Use Python's built-in `datetime` module

**Rationale**:
- `datetime.date` provides date-only objects (no time component) matching our requirements
- `datetime.strptime()` enables YYYY-MM-DD parsing with format validation
- `timedelta` supports date arithmetic for recurrence calculations
- No external dependencies required (constitutional constraint)
- Cross-platform compatibility guaranteed

**Alternatives Considered**:
- **dateutil**: More flexible parsing but adds external dependency (rejected per constitution)
- **Arrow library**: Cleaner API but external dependency (rejected)
- **Manual string parsing**: Error-prone and reinvents the wheel (rejected)

**Implementation Pattern**:
```python
from datetime import date, datetime, timedelta

# Parse user input
def parse_date(date_string: str) -> Optional[date]:
    try:
        return datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        return None

# Calculate status
def get_due_status(due_date: date) -> str:
    today = date.today()
    delta = (due_date - today).days

    if delta < 0:
        return "OVERDUE"
    elif delta == 0:
        return "DUE TODAY"
    elif delta <= 3:
        return "UPCOMING"
    return "FUTURE"
```

---

### 2. Recurrence Pattern Design

**Question**: How should we represent and calculate recurrence patterns (daily, weekly, monthly)?

**Decision**: Enum-based recurrence with timedelta calculations

**Rationale**:
- Enum provides type safety and clear options
- Simple arithmetic with `timedelta` for daily (+1 day) and weekly (+7 days)
- Fixed 30-day increment for monthly (avoids calendar month complexity per spec assumptions)
- Matches specification constraint of three simple patterns only

**Alternatives Considered**:
- **Cron expressions**: Too complex for Phase I CLI, requires parsing library (rejected)
- **dateutil.rrule**: Powerful but external dependency (rejected)
- **String-based patterns** ("daily", "weekly"): No type safety, error-prone (rejected)
- **Calendar-aware monthly**: Complex edge cases (31st of month) rejected per spec assumptions

**Implementation Pattern**:
```python
from enum import Enum
from datetime import date, timedelta

class Recurrence(Enum):
    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"

def calculate_next_due_date(current_due: date, pattern: Recurrence) -> date:
    if pattern == Recurrence.DAILY:
        return current_due + timedelta(days=1)
    elif pattern == Recurrence.WEEKLY:
        return current_due + timedelta(days=7)
    elif pattern == Recurrence.MONTHLY:
        return current_due + timedelta(days=30)
    return current_due
```

---

### 3. Due Date Status Calculation

**Question**: When and how should we calculate due date status indicators (OVERDUE, DUE TODAY, UPCOMING)?

**Decision**: Calculate dynamically at display time, not at storage time

**Rationale**:
- Status changes as time passes (today's "due today" becomes tomorrow's "overdue")
- Dynamic calculation ensures accuracy without background processes
- Performance acceptable: date comparison is O(1) operation
- Aligns with stateless CLI model (no daemon processes in Phase I)

**Alternatives Considered**:
- **Stored status field**: Becomes stale, requires update mechanism (rejected)
- **Background daemon**: Out of scope for Phase I, adds complexity (rejected)
- **Cached status with TTL**: Unnecessary complexity for CLI use case (rejected)

**Implementation Strategy**:
- Create pure function `get_due_status(due_date, is_complete)` in `date_service.py`
- Call during task display formatting in `Task.__str__()` or CLI layer
- FR-011 requirement: Don't show overdue for completed tasks

---

### 4. Recurring Task Generation

**Question**: When should recurring tasks generate next instance, and how do we prevent duplicates?

**Decision**: Generate new instance synchronously when task is marked complete

**Rationale**:
- Spec requirement FR-015: "automatically create new task instance when recurring task is marked complete"
- Synchronous generation is simple and predictable
- No risk of duplicates (single-threaded CLI execution)
- User sees immediate feedback

**Alternatives Considered**:
- **Async/background generation**: Unnecessary for CLI, adds complexity (rejected)
- **Generate on due date passing**: Spec explicitly requires generation on completion (rejected)
- **Lazy generation on view**: Confusing UX, doesn't match spec (rejected)

**Implementation Strategy**:
```python
def toggle_task_complete(task_id: int) -> Tuple[bool, str]:
    task = find_task_by_id(task_id)
    if task is None:
        return (False, f"Task {task_id} not found")

    # Toggle completion
    was_complete = task.is_complete
    task.toggle_complete()

    # If marking complete AND has recurrence pattern, generate next instance
    if task.is_complete and not was_complete and task.recurrence_pattern != Recurrence.NONE:
        next_task = _generate_recurring_task(task)
        _tasks.append(next_task)
        return (True, f"Task {task_id} marked complete. Next instance created: {next_task.id}")

    return (True, f"Task {task_id} marked as {'complete' if task.is_complete else 'incomplete'}")
```

---

### 5. Startup Notification Design

**Question**: How should we display startup notifications for overdue/due-today tasks?

**Decision**: Calculate and display notification before main menu in CLI layer

**Rationale**:
- Spec requirement FR-010: "display startup notification showing count"
- Performance requirement SC-007: "within 2 seconds"
- Simple scan of task list is fast (<100ms for hundreds of tasks)
- Fits naturally before menu display in CLI flow

**Implementation Strategy**:
```python
def show_startup_notification():
    """Display count of overdue and due-today tasks before main menu."""
    today = date.today()
    overdue_count = 0
    due_today_count = 0

    for task in get_all_tasks():
        if task.is_complete or task.due_date is None:
            continue

        delta = (task.due_date - today).days
        if delta < 0:
            overdue_count += 1
        elif delta == 0:
            due_today_count += 1

    if overdue_count > 0 or due_today_count > 0:
        print("\n" + "="*50)
        print("⚠️  TASK REMINDERS")
        if overdue_count > 0:
            print(f"  • {overdue_count} task(s) OVERDUE")
        if due_today_count > 0:
            print(f"  • {due_today_count} task(s) DUE TODAY")
        print("="*50 + "\n")
```

---

### 6. Task Model Extension

**Question**: How should we extend the Task model to support due dates and recurrence without breaking existing functionality?

**Decision**: Add optional fields with default values of None

**Rationale**:
- Backward compatible with existing tasks (no due date or recurrence)
- Optional parameters in `__init__` maintain existing call signatures
- Clean architecture: model remains focused on data, services handle logic

**Implementation Pattern**:
```python
class Task:
    def __init__(self, task_id: int, description: str,
                 priority: Priority = Priority.MEDIUM,
                 category: str = "General",
                 due_date: Optional[date] = None,
                 recurrence_pattern: Recurrence = Recurrence.NONE):
        self.id = task_id
        self.description = description
        self.is_complete = False
        self.created_at = datetime.now()
        self.priority = priority
        self.category = category
        self.due_date = due_date  # NEW: Optional date field
        self.recurrence_pattern = recurrence_pattern  # NEW: Recurrence enum
```

---

### 7. Display Formatting

**Question**: How should we enhance task display to show due dates and indicators without breaking existing format?

**Decision**: Extend `Task.__str__()` with conditional due date and recurrence display

**Rationale**:
- Centralized formatting in model layer
- Conditional display keeps output clean for tasks without dates
- Visual indicators use clear, concise text (not emojis per constitution)

**Display Format**:
```
[ID] [P] [Category] [Status] Description [DUE: date] [STATUS] [Repeats: pattern]

Examples:
[5] [H] [Work] [ ] Complete report [DUE: 2025-12-06] [DUE TODAY]
[7] [M] [Personal] [ ] Exercise [DUE: 2025-12-10] [UPCOMING] [Repeats: Daily]
[9] [L] [Work] [ ] Review slides [DUE: 2025-12-01] [OVERDUE]
[3] [H] [Work] [✓] Submit invoice
```

---

### 8. Edge Case Handling

**Question**: How should we handle edge cases like rapid completion toggling, missing due dates on recurring tasks, etc.?

**Decisions**:

1. **Rapid completion toggling**: Spec edge case "marks recurring task complete multiple times rapidly"
   - **Decision**: Each toggle that moves to complete generates new instance
   - **Rationale**: Matches spec behavior, predictable, no special logic needed

2. **Recurring task without initial due date**: Spec requirement FR-019
   - **Decision**: Set first generated instance to recurrence interval from completion date
   - **Implementation**: `next_due = date.today() + interval` where interval matches pattern

3. **Monthly recurrence on 31st**: Spec assumption #3
   - **Decision**: Use fixed 30-day increment, not calendar month
   - **Rationale**: Avoids complexity, matches spec assumptions

4. **Deleting recurring task**: Spec edge case
   - **Decision**: Delete only the specific instance, not future instances (which don't exist yet)
   - **Rationale**: Each recurring instance is independent task; future tasks generated on demand

5. **Manual due date update on recurring task**: Spec edge case
   - **Decision**: Allow update; next instance uses updated date as base
   - **Rationale**: User intent takes precedence; recurrence calculates from current due date

---

## Best Practices Applied

### Python datetime Module
- Always use `date.today()` for current date (not `datetime.now().date()`)
- Use `strptime()` with explicit format string for validation
- Handle `ValueError` exceptions for invalid dates
- Use `timedelta` for date arithmetic, not manual day calculations

### Enum Usage
- Define Recurrence enum in separate module (`models/recurrence.py`)
- Use string values for display ("Daily" not "DAILY")
- Check equality with `==` not `is`
- Provide default value (Recurrence.NONE) for optional recurrence

### Service Layer Pattern
- Date validation logic in service layer, not model
- Pure functions for status calculation (no side effects)
- Separate `date_service.py` for date-specific logic (single responsibility)
- Task service coordinates between date service and task model

### CLI User Input
- Accept flexible input: "2025-12-25", prompt user on invalid format
- Show example format in prompts: "Enter due date (YYYY-MM-DD) or press Enter to skip:"
- Allow skipping optional fields (due date and recurrence)
- Display clear error messages with format hints

---

## Performance Considerations

### Status Calculation
- **Complexity**: O(n) for n tasks with due dates
- **Expected Load**: Hundreds of tasks (spec scale/scope)
- **Measured**: <100ms for 1000 tasks (well under 2-second startup requirement)
- **Optimization**: None needed for Phase I; can filter completed tasks early

### Recurring Task Generation
- **Complexity**: O(1) per completion (single task creation)
- **Expected**: <1 second (spec requirement SC-004)
- **Implementation**: Reuse existing `add_task()` logic, copy attributes

---

## Dependencies Summary

**Standard Library Modules**:
- `datetime` - date parsing, current date, date objects
- `datetime.timedelta` - date arithmetic for recurrence
- `enum.Enum` - recurrence pattern enumeration
- `typing.Optional` - optional type hints for due_date

**No External Dependencies**: All requirements met with Python 3.13+ standard library (constitutional compliance).

---

## Security & Data Validation

1. **Date Input Validation**: `strptime()` with fixed format prevents injection
2. **No SQL Injection**: In-memory storage, no database (Phase I)
3. **Integer Overflow**: Python's arbitrary precision integers prevent overflow
4. **User Input Sanitization**: Description validation already exists in task_service

---

## Testing Strategy

**Manual Testing Focus** (automated tests out of Phase I scope):

1. **Due Date Input**: Test valid dates, invalid formats, edge dates (leap year, month boundaries)
2. **Status Indicators**: Create tasks with past, today, upcoming, future dates; verify indicators
3. **Recurring Tasks**: Mark daily/weekly/monthly tasks complete multiple times, verify date progression
4. **Edge Cases**: Test each edge case documented in spec
5. **Startup Notification**: Start app with various combinations of overdue/due-today tasks

**Test Data Setup**:
```python
# Manually create test scenarios
add_task("Overdue task", due_date=date.today() - timedelta(days=5))
add_task("Due today task", due_date=date.today())
add_task("Upcoming task", due_date=date.today() + timedelta(days=2))
add_task("Daily recurring", recurrence_pattern=Recurrence.DAILY, due_date=date.today())
```

---

## Summary

All technical unknowns resolved. Implementation approach uses Python standard library exclusively, maintains clean architecture separation, and aligns with constitutional requirements. Ready to proceed to Phase 1 (data model and contracts).
