# Data Model: Basic Level - Core Essentials

**Feature**: 001-basic-core-essentials
**Date**: 2025-12-05
**Status**: Complete

## Overview

This document specifies the data model for Phase I todo application. The model consists of a single entity (Task) with in-memory storage and simple CRUD operations.

## Entities

### Task

Represents a single todo item that users can create, view, update, complete, and delete.

**Attributes**:

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | integer | Yes | Auto-assigned | Unique, > 0 | Auto-incrementing identifier starting from 1 |
| `description` | string | Yes | None | 1-500 chars | User-provided text describing the task |
| `is_complete` | boolean | Yes | False | True/False | Completion status (False = incomplete, True = complete) |
| `created_at` | datetime | Yes | Current time | Valid datetime | Timestamp when task was created (for ordering) |

**Validation Rules**:

1. **Description**:
   - MUST NOT be empty (length > 0)
   - MUST NOT exceed 500 characters
   - Leading/trailing whitespace should be trimmed before validation
   - Empty after trimming = validation failure

2. **ID**:
   - Assigned by system, not user-provided
   - Never reused (even after deletion)
   - Monotonically increasing within session

3. **Status**:
   - Boolean only (no partial states)
   - Toggleable between True and False
   - Cannot be null/undefined

4. **Timestamp**:
   - Assigned at creation time
   - Immutable (never changes after creation)
   - Used for display ordering (oldest first)

**State Transitions**:

```
[Created] (is_complete=False)
    ↓
    ↓ (user marks complete)
    ↓
[Complete] (is_complete=True)
    ↓
    ↓ (user marks incomplete)
    ↓
[Incomplete] (is_complete=False)
    ↓
    ↓ (user updates description)
    ↓
[Updated] (description changed, status preserved)
    ↓
    ↓ (user deletes)
    ↓
[Deleted] (removed from memory)
```

**Python Representation**:

```python
from datetime import datetime

class Task:
    """
    Represents a todo task with unique ID, description, completion status, and timestamp.

    Attributes:
        id (int): Unique identifier (auto-assigned, positive integer)
        description (str): Task description (1-500 characters)
        is_complete (bool): Completion status (False=incomplete, True=complete)
        created_at (datetime): Creation timestamp (for ordering)
    """

    def __init__(self, task_id: int, description: str):
        """
        Initialize a new Task instance.

        Args:
            task_id: Unique identifier assigned by service layer
            description: Task description (already validated)
        """
        self.id = task_id
        self.description = description
        self.is_complete = False
        self.created_at = datetime.now()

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

    def __str__(self) -> str:
        """String representation for display."""
        status = "✓" if self.is_complete else " "
        return f"[{self.id}] [{status}] {self.description}"
```

## Relationships

**None** - Single entity model for Phase I. Future phases may introduce:
- Phase II: User entity (if multi-user support added)
- Intermediate Level: Category/Tag entities (for organization features)
- Advanced Level: RecurrenceRule entity (for recurring tasks)

## Storage

### In-Memory Structure

**Service Layer Maintains**:

```python
# In task_service.py module-level state
_tasks: list[Task] = []        # Ordered list of Task instances
_next_id: int = 1              # Auto-increment counter
```

**Operations**:

| Operation | Complexity | Implementation |
|-----------|------------|----------------|
| Add Task | O(1) | Append to list, increment counter |
| Get All Tasks | O(1) | Return list reference |
| Find by ID | O(n) | Linear search (acceptable for <100 tasks) |
| Update Task | O(n) | Find + modify in place |
| Delete Task | O(n) | Find + remove from list |
| Toggle Complete | O(n) | Find + toggle boolean |

**Data Lifecycle**:

1. **Session Start**: `_tasks = []`, `_next_id = 1`
2. **Add Task**: Create Task instance, append to `_tasks`, increment `_next_id`
3. **Operations**: Modify tasks in `_tasks` list
4. **Session End**: All data lost (in-memory only, no persistence)

### Access Patterns

**Primary Access**: By ID (user references tasks by displayed ID number)

**Display Order**: Creation time ascending (oldest task first)
- Maintained naturally by list insertion order
- `created_at` timestamp enables future sorting features (Intermediate Level)

**Concurrency**: Not applicable (single-user, single-threaded CLI)

## Data Integrity

### Constraints Enforced by Service Layer

1. **Uniqueness**: Task IDs are unique within session
2. **Referential Integrity**: Operations on non-existent IDs return clear errors
3. **Immutability**: Task ID and `created_at` never change after creation
4. **Validation**: Description length and emptiness checked before creation/update

### Error Conditions

| Condition | Detection | User Feedback |
|-----------|-----------|---------------|
| Empty description | Before create/update | "Error: Task description cannot be empty" |
| Description too long | Before create/update | "Error: Description must be 500 characters or less" |
| Task ID not found | During update/delete/toggle | "Error: Task with ID {id} not found" |
| Invalid ID format | CLI input parsing | "Error: Please enter a valid task number" |

## Migration Path

**Phase I → Phase II**: Add persistence layer
- Task model remains unchanged
- Service layer adds database operations
- In-memory list becomes cache/staging area

**Phase II → Intermediate**: Add categories/tags
- Task gains `category_id` and `tags` attributes
- Backward compatible (optional fields)
- No breaking changes to existing Task API

**Future Considerations**:
- Audit trail: Add `updated_at` timestamp (Intermediate level)
- Soft delete: Add `deleted_at` timestamp (Advanced level)
- Priority: Add `priority` enum (Intermediate level)
- Due date: Add `due_date` datetime (Advanced level)

## Validation Reference

**Service Layer Validation Logic**:

```python
def validate_description(description: str) -> tuple[bool, str]:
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
        return (False, "Description must be 500 characters or less")

    return (True, "")
```

## Testing Considerations

**Data Model Tests** (Manual for Phase I):

1. **Task Creation**:
   - Verify ID assignment
   - Verify default status (incomplete)
   - Verify timestamp set
   - Verify description stored correctly

2. **Validation**:
   - Empty description rejected
   - 500-character description accepted
   - 501-character description rejected
   - Whitespace-only description rejected

3. **State Transitions**:
   - Toggle incomplete → complete
   - Toggle complete → incomplete
   - Update description preserves status
   - Delete removes from list

4. **Edge Cases**:
   - Add 100 tasks (performance check)
   - Delete all tasks (empty list handling)
   - Rapid add/delete/update sequence
   - Special characters in description

## Summary

The Task entity provides a simple, robust foundation for Phase I MVP:
- **4 attributes** (id, description, is_complete, created_at)
- **O(n) operations** acceptable for target scale (<100 tasks)
- **In-memory storage** with list-based implementation
- **Clear validation rules** enforced at service layer
- **Migration-ready** structure for future enhancement

This design satisfies all functional requirements (FR-001 through FR-014) while maintaining constitutional principles of simplicity and clean architecture.
