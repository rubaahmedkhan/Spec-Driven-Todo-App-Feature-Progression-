# Data Model: Intermediate Level - Organization & Usability

**Feature**: 002-intermediate-organization
**Date**: 2025-12-05
**Purpose**: Define data structures and entities for priorities, categories, search/filter, and sort functionality

---

## Overview

This data model extends the Basic Level Task entity with priority and category attributes while maintaining backward compatibility. No new entity types are introduced - the feature enhances the existing Task model and adds supporting enumerations.

---

## Entities

### 1. Priority (Enumeration)

**Purpose**: Enumeration of valid priority levels for task urgency classification

**Type**: Python Enum

**Values**:
```python
from enum import Enum

class Priority(Enum):
    HIGH = "High"      # Urgent or important tasks requiring immediate attention
    MEDIUM = "Medium"  # Standard priority tasks (default)
    LOW = "Low"        # Tasks that can be deferred or are less critical
```

**Usage**:
- Task attribute type
- Filter parameter
- Sort key
- Display indicator

**Validation**:
- Only these three values are valid
- String inputs mapped to enum values (case-insensitive)
- User inputs: "H", "M", "L", "High", "Medium", "Low" all accepted

**Display**:
- Short form: `[H]`, `[M]`, `[L]`
- Full form: "High", "Medium", "Low"

---

### 2. Task (Enhanced Entity)

**Purpose**: Represents a single todo item with priority and category organization

**Python Implementation**:
```python
from datetime import datetime
from models.priority import Priority

class Task:
    """
    Enhanced todo task with priority and category attributes.

    Attributes:
        id (int): Unique identifier (auto-assigned, positive integer)
        description (str): Task description (1-500 characters)
        is_complete (bool): Completion status (False=incomplete, True=complete)
        created_at (datetime): Creation timestamp (for ordering and sorting)
        priority (Priority): Priority level (High, Medium, or Low) - NEW
        category (str): Category/tag (1-20 characters) - NEW
    """

    def __init__(self,
                 task_id: int,
                 description: str,
                 priority: Priority = Priority.MEDIUM,
                 category: str = "General"):
        """
        Initialize a new Task instance.

        Args:
            task_id: Unique identifier assigned by service layer
            description: Task description (already validated)
            priority: Priority level (defaults to MEDIUM)
            category: Category/tag (defaults to "General")
        """
        self.id = task_id
        self.description = description
        self.is_complete = False
        self.created_at = datetime.now()
        self.priority = priority        # NEW
        self.category = category          # NEW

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
        String representation for display with priority and category.

        Returns:
            Formatted string: "[id] [priority] [category] [status] description"
            Example: "[1] [H] [Work] [ ] Complete project report"

        Truncation:
            - Category: First 8 characters if longer
            - Description: First 45 characters if longer
        """
        status = "✓" if self.is_complete else " "
        priority_indicator = self.priority.value[0]  # H, M, or L
        category_display = self.category[:8]

        description_display = self.description
        if len(description_display) > 45:
            description_display = description_display[:45] + "..."

        return f"[{self.id}] [{priority_indicator}] [{category_display}] [{status}] {description_display}"
```

**Attributes Detail**:

| Attribute | Type | Source | Constraints | Default | New? |
|-----------|------|--------|-------------|---------|------|
| `id` | int | Service layer | Positive, unique, auto-increment | N/A | No |
| `description` | str | User input | 1-500 chars, non-empty | N/A | No |
| `is_complete` | bool | Calculated | True or False | False | No |
| `created_at` | datetime | System | UTC timestamp | `datetime.now()` | No |
| `priority` | Priority | User input or default | HIGH, MEDIUM, or LOW | MEDIUM | **Yes** |
| `category` | str | User input or default | 1-20 chars, non-empty | "General" | **Yes** |

**State Transitions**:
```
NEW TASK
    ↓ (create with optional priority/category)
INCOMPLETE (is_complete=False, priority=MEDIUM, category="General")
    ↓ (toggle_complete)
COMPLETE (is_complete=True, priority unchanged, category unchanged)
    ↓ (toggle_complete)
INCOMPLETE
    ↓ (update_priority)
INCOMPLETE (priority changed, other attributes unchanged)
    ↓ (update_category)
INCOMPLETE (category changed, other attributes unchanged)
    ↓ (update_description)
INCOMPLETE (description changed, other attributes unchanged)
    ↓ (delete)
DELETED (removed from system)
```

**Backward Compatibility**:
- Existing code calling `Task(task_id, description)` continues working
- Priority defaults to MEDIUM, category defaults to "General"
- All existing methods (toggle_complete, update_description) unchanged
- New methods (update_priority, update_category) are additive

---

## Service Layer State

### Module-Level Variables (task_service.py)

**Existing State** (from Basic Level):
```python
_tasks: List[Task] = []          # In-memory task storage
_next_id: int = 1                # Auto-increment counter for task IDs
```

**New State** (for Intermediate Level):
```python
_current_sort_order: Optional[Tuple[str, bool]] = None
# Tuple: (sort_field: str, reverse: bool)
# sort_field: "priority", "category", "created_at", "description"
# reverse: True for descending, False for ascending
# None = default order (creation date, oldest first)
```

**Sort Order Persistence**:
- Maintained for session duration
- Applied automatically to `get_all_tasks()` result
- Resets to None on application restart
- Can be explicitly cleared by user (return to default order)

---

## Validation Rules

### Priority Validation

**Input Formats** (case-insensitive):
- Short form: "H", "M", "L"
- Full form: "High", "Medium", "Low"

**Validation Function** (service layer):
```python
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
```

---

### Category Validation

**Constraints**:
- Length: 1-20 characters (after trimming whitespace)
- Non-empty after trimming
- Any string value accepted (user-defined categories)

**Validation Function** (service layer):
```python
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
```

---

## Relationships

### Task Relationships (Unchanged from Basic Level)

```
Task (1) ←→ (1) Task Service
    ↓
  No relationships to other entities
  (self-contained entity with all attributes)
```

**Notes**:
- Tasks do not reference each other (no parent/child relationships)
- Tasks do not reference separate Category entities (categories are strings)
- Tasks do not reference separate Priority entities (priorities are enum values)
- All task data is contained within the Task instance

---

## Data Flow

### Task Creation with Priority and Category

```
User Input (description, priority, category)
    ↓
CLI Layer (menu.py)
    ↓ (collect inputs)
Service Layer (task_service.py)
    ↓ (validate_description, validate_priority, validate_category)
Validation Results
    ↓ (if all valid)
Task Constructor
    ↓ (new Task(next_id, description, priority, category))
Task Instance
    ↓ (append to _tasks, increment _next_id)
Return (success=True, message, task)
    ↓
CLI Layer
    ↓ (display confirmation)
User Sees Task in List
```

### Search/Filter/Sort Flow

```
User Input (filter criteria: status, priority, category, keyword; sort order)
    ↓
CLI Layer (menu.py)
    ↓ (collect filter/sort parameters)
Service Layer (task_service.py)
    ↓ (filter_tasks function)
Apply Filters Sequentially
    1. Status filter (complete/incomplete/all)
    2. Priority filter (High/Medium/Low/all)
    3. Category filter (specific category/all)
    4. Keyword search (substring match)
    ↓
Filtered Task List
    ↓ (apply sort if specified)
Sort by Selected Criteria
    ↓ (sorted() with key function)
Sorted Task List
    ↓ (store _current_sort_order)
Return Filtered & Sorted Tasks
    ↓
CLI Layer
    ↓ (display results)
User Sees Filtered/Sorted List
```

---

## Invariants

### Task Invariants (Extended from Basic Level)

1. **ID Uniqueness**: `task.id` is unique across all tasks in `_tasks`
2. **ID Positivity**: `task.id > 0` for all tasks
3. **ID Sequential**: IDs increment sequentially (1, 2, 3, ...)
4. **Description Non-Empty**: `len(task.description.strip()) > 0` always true
5. **Description Length**: `len(task.description) ≤ 500` always true
6. **Priority Validity**: `task.priority` is one of `Priority.HIGH`, `Priority.MEDIUM`, `Priority.LOW` - **NEW**
7. **Category Non-Empty**: `len(task.category.strip()) > 0` always true - **NEW**
8. **Category Length**: `len(task.category) ≤ 20` always true - **NEW**
9. **Created At Immutable**: `task.created_at` never changes after initialization

### Service Layer Invariants

1. **Unique IDs**: No two tasks in `_tasks` have the same `id`
2. **ID Counter**: `_next_id > max(task.id for task in _tasks)` if tasks exist
3. **Sort Order Validity**: If `_current_sort_order` is not None, it's a valid (field, reverse) tuple
4. **Filter Consistency**: Filtering the same list with same criteria always returns same results

---

## Performance Characteristics

### Space Complexity

| Structure | Size | Notes |
|-----------|------|-------|
| Task instance | ~200 bytes | 6 attributes (int, str, bool, datetime, enum, str) |
| 1000 tasks | ~200 KB | Linear growth |
| Priority enum | ~100 bytes | Singleton (shared across all tasks) |
| Service state | <1 KB | Module variables (_tasks list, _next_id, _current_sort_order) |

**Total Memory**: <250 KB for 1000 tasks (acceptable for in-memory storage)

### Time Complexity

| Operation | Complexity | 1000 Tasks | Notes |
|-----------|------------|------------|-------|
| Create task | O(1) | <1ms | Append to list |
| Get all tasks | O(n) | ~1ms | List copy |
| Find by ID | O(n) | ~1ms | Linear search |
| Update task | O(n) | <1ms | Find + update |
| Delete task | O(n) | <1ms | Find + remove |
| Search (keyword) | O(n*m) | ~10ms | n=tasks, m=keyword length |
| Filter (status/priority/category) | O(n*f) | ~20ms | n=tasks, f=active filters |
| Sort | O(n log n) | ~5ms | Python's TimSort |

**All operations meet success criteria** (<1 second for 1000 tasks)

---

## Migration Strategy

**Basic Level → Intermediate Level**:

Since tasks are in-memory only (no persistence), no data migration is needed. However, for compatibility:

1. **Existing Tasks** (created before Intermediate Level):
   - If code is enhanced in-place, existing Task instances need to be recreated with defaults
   - On application restart, all tasks are lost (in-memory), so migration is automatic

2. **Code Compatibility**:
   ```python
   # Old code (still works)
   task = Task(1, "Buy groceries")
   # Result: priority=MEDIUM, category="General" (defaults applied)

   # New code (explicit)
   task = Task(2, "Team meeting", Priority.HIGH, "Work")
   # Result: priority=HIGH, category="Work"
   ```

3. **Service Layer Compatibility**:
   - Existing functions maintain signatures: `add_task(description)` → uses defaults
   - New overloads: `add_task(description, priority, category)` → explicit values

**No breaking changes** - all existing code continues to work unchanged.

---

## Summary

### New Entities: 1
- **Priority** (Enum): HIGH, MEDIUM, LOW

### Enhanced Entities: 1
- **Task**: +2 attributes (priority, category), +2 methods (update_priority, update_category)

### New Service State: 1
- **_current_sort_order**: Optional sort configuration for session persistence

### Validation Functions: 2
- **validate_priority**: Parse and validate priority input
- **validate_category**: Validate category length and non-emptiness

### Invariants Added: 3
- Priority validity
- Category non-emptiness
- Category length constraint

### Performance: ✅ All Operations <1 Second
- Search: O(n) → ~10ms for 1000 tasks
- Filter: O(n*f) → ~20ms for 1000 tasks
- Sort: O(n log n) → ~5ms for 1000 tasks

### Backward Compatibility: ✅ Full
- Optional parameters with defaults
- No breaking changes to existing code
- Additive-only modifications
