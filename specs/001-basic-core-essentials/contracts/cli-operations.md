# CLI Operations Contract: Basic Level - Core Essentials

**Feature**: 001-basic-core-essentials
**Date**: 2025-12-05
**Version**: 1.0

## Overview

This document specifies the command-line interface contracts for all todo application operations. Each operation defines inputs, outputs, success conditions, and error conditions.

## Menu Interface

### Main Menu Display

**Format**:
```
=====================================
        Todo App - Main Menu
=====================================

1. View all tasks
2. Add new task
3. Mark task complete/incomplete
4. Update task description
5. Delete task
6. Exit

Enter your choice (1-6):
```

**Behavior**:
- Display after every operation completes
- Accept single digit input (1-6)
- Invalid input shows error and redisplays menu
- Loop until user selects option 6 (Exit)

---

## Operation 1: View All Tasks

### User Story
US1 (P1) - Add and View Tasks

### Input
- Menu selection: `1`
- No additional parameters

### Output - With Tasks

**Format**:
```
=====================================
           Your Tasks
=====================================

[1] [ ] Buy groceries
[2] [✓] Write report
[3] [ ] Call dentist

Total: 3 tasks (1 complete, 2 incomplete)
```

**Display Rules**:
- Tasks ordered by creation time (oldest first)
- Format: `[ID] [STATUS] DESCRIPTION`
- Status: `[✓]` for complete, `[ ]` for incomplete
- Summary line shows total count and completion breakdown
- Clear section separator

### Output - Empty List

**Format**:
```
=====================================
           Your Tasks
=====================================

No tasks yet. Add your first task to get started!

Total: 0 tasks
```

### Success Conditions
- All existing tasks displayed
- Correct status indicators
- Proper ordering maintained
- Accurate summary counts

### Error Conditions
None (read-only operation)

---

## Operation 2: Add New Task

### User Story
US1 (P1) - Add and View Tasks

### Input
- Menu selection: `2`
- Prompt: `Enter task description:`
- User input: Text string (1-500 characters)

### Process Flow
```
1. Display prompt
2. Read user input
3. Trim whitespace
4. Validate description (non-empty, ≤500 chars)
5a. If valid: Create task, show success
5b. If invalid: Show error, return to menu
```

### Output - Success

**Format**:
```
Enter task description: Buy groceries

✓ Task added successfully! (ID: 1)
```

**Side Effects**:
- New task created with next available ID
- Status set to incomplete (False)
- Timestamp set to current time
- Task added to in-memory list

### Output - Error: Empty Description

**Format**:
```
Enter task description:

✗ Error: Task description cannot be empty
```

### Output - Error: Description Too Long

**Format**:
```
Enter task description: [501+ characters]

✗ Error: Description must be 500 characters or less (you entered 523)
```

### Success Conditions
- Task created with unique ID
- Task appears in View All Tasks
- Success message displays new task ID

### Error Conditions
1. Empty description (after trimming)
2. Description exceeds 500 characters

---

## Operation 3: Mark Task Complete/Incomplete

### User Story
US2 (P2) - Mark Tasks Complete

### Input
- Menu selection: `3`
- Prompt: `Enter task ID to toggle:`
- User input: Integer task ID

### Process Flow
```
1. Display prompt
2. Read task ID
3. Validate ID format (integer)
4. Find task by ID
5a. If found: Toggle status, show new status
5b. If not found: Show error, return to menu
```

### Output - Success (Mark Complete)

**Format**:
```
Enter task ID to toggle: 1

✓ Task 1 marked as complete: "Buy groceries"
```

### Output - Success (Mark Incomplete)

**Format**:
```
Enter task ID to toggle: 1

✓ Task 1 marked as incomplete: "Buy groceries"
```

**Side Effects**:
- Task `is_complete` toggled (False→True or True→False)
- Change immediately visible in View All Tasks

### Output - Error: Task Not Found

**Format**:
```
Enter task ID to toggle: 99

✗ Error: Task with ID 99 not found
```

### Output - Error: Invalid ID Format

**Format**:
```
Enter task ID to toggle: abc

✗ Error: Please enter a valid task number
```

### Success Conditions
- Task status toggled successfully
- Confirmation message shows current status
- Status change persists in memory

### Error Conditions
1. Task ID does not exist
2. Invalid ID format (non-integer)

---

## Operation 4: Update Task Description

### User Story
US3 (P3) - Update Task Details

### Input
- Menu selection: `4`
- Prompt 1: `Enter task ID to update:`
- User input 1: Integer task ID
- Prompt 2: `Enter new description:`
- User input 2: Text string (1-500 characters)

### Process Flow
```
1. Display ID prompt
2. Read task ID
3. Validate ID format and existence
4a. If task not found: Show error, return to menu
4b. If task found: Display current description
5. Display description prompt
6. Read new description
7. Validate description (non-empty, ≤500 chars)
8a. If valid: Update task, show success
8b. If invalid: Show error, return to menu (task unchanged)
```

### Output - Success

**Format**:
```
Enter task ID to update: 1
Current description: "Buy groceries"

Enter new description: Buy groceries and eggs

✓ Task 1 updated successfully
Old: "Buy groceries"
New: "Buy groceries and eggs"
```

**Side Effects**:
- Task description updated
- Status (complete/incomplete) preserved
- Update immediately visible in View All Tasks

### Output - Error: Task Not Found

**Format**:
```
Enter task ID to update: 99

✗ Error: Task with ID 99 not found
```

### Output - Error: Empty New Description

**Format**:
```
Enter task ID to update: 1
Current description: "Buy groceries"

Enter new description:

✗ Error: Task description cannot be empty
Task 1 was not modified
```

### Output - Error: Description Too Long

**Format**:
```
Enter task ID to update: 1
Current description: "Buy groceries"

Enter new description: [501+ characters]

✗ Error: Description must be 500 characters or less (you entered 523)
Task 1 was not modified
```

### Success Conditions
- Task description updated in memory
- Old and new descriptions displayed for confirmation
- Completion status unchanged

### Error Conditions
1. Task ID does not exist
2. Invalid ID format (non-integer)
3. New description is empty (after trimming)
4. New description exceeds 500 characters

---

## Operation 5: Delete Task

### User Story
US4 (P4) - Delete Tasks

### Input
- Menu selection: `5`
- Prompt: `Enter task ID to delete:`
- User input: Integer task ID

### Process Flow
```
1. Display prompt
2. Read task ID
3. Validate ID format (integer)
4. Find task by ID
5a. If found: Display confirmation prompt
5b. If not found: Show error, return to menu
6. Read confirmation (y/n)
7a. If confirmed: Delete task, show success
7b. If cancelled: Return to menu (no deletion)
```

### Output - Success

**Format**:
```
Enter task ID to delete: 1
Task to delete: [1] [ ] Buy groceries

Are you sure you want to delete this task? (y/n): y

✓ Task 1 deleted successfully: "Buy groceries"
```

**Side Effects**:
- Task removed from in-memory list
- Task no longer appears in View All Tasks
- Task ID not reused

### Output - Cancelled

**Format**:
```
Enter task ID to delete: 1
Task to delete: [1] [ ] Buy groceries

Are you sure you want to delete this task? (y/n): n

Deletion cancelled. Task 1 was not deleted.
```

### Output - Error: Task Not Found

**Format**:
```
Enter task ID to delete: 99

✗ Error: Task with ID 99 not found
```

### Output - Error: Invalid ID Format

**Format**:
```
Enter task ID to delete: abc

✗ Error: Please enter a valid task number
```

### Success Conditions
- Task deleted from memory after confirmation
- Confirmation message displays deleted task details
- Deletion permanent (cannot undo in Phase I)

### Error Conditions
1. Task ID does not exist
2. Invalid ID format (non-integer)
3. User cancels deletion (not an error, just no action)

---

## Operation 6: Exit

### Input
- Menu selection: `6`
- No additional parameters

### Output

**Format**:
```
Thank you for using Todo App. All tasks have been cleared from memory.
Goodbye!
```

**Side Effects**:
- Application terminates
- All tasks lost (in-memory storage)
- Exit code: 0 (success)

### Success Conditions
- Clean application exit
- Farewell message displayed
- No errors or exceptions

### Error Conditions
None

---

## Error Handling

### General Principles

1. **User-Friendly**: Error messages explain what went wrong and how to fix it
2. **Non-Fatal**: Errors return to menu, never crash the application
3. **Specific**: Different errors have distinct messages
4. **Actionable**: Tell user what to do next

### Invalid Menu Choice

**Input**: Any value not in 1-6 range

**Output**:
```
Invalid choice. Please enter a number between 1 and 6.
```

**Behavior**: Redisplay menu immediately

### Invalid Integer Input

**Context**: Task ID prompts (operations 3, 4, 5)

**Output**:
```
✗ Error: Please enter a valid task number
```

**Behavior**: Return to main menu

### Empty Input

**Context**: Description prompts (operations 2, 4)

**Output**:
```
✗ Error: Task description cannot be empty
```

**Behavior**: Return to main menu

---

## Display Formatting

### Symbols

- Success: `✓`
- Error: `✗`
- Complete task: `[✓]`
- Incomplete task: `[ ]`

### Separators

- Section header: `=====================================`
- Between operations: Single blank line

### Text Truncation

**Long Descriptions** (>60 characters):
```
[1] [ ] This is a very long task description that exceeds sixty charact...
```

**Truncation Rules**:
- Truncate at 60 characters
- Add ellipsis (`...`) to indicate truncation
- Full description available in update/delete confirmation prompts

---

## Performance Requirements

Derived from Success Criteria:

- **SC-001**: Operations complete within 3 seconds
- **SC-006**: Handle 100 tasks without noticeable degradation (<1 second operations)

### Acceptable Latency

| Operation | Target Time | Max Acceptable |
|-----------|-------------|----------------|
| View All | <100ms | 1 second |
| Add Task | <50ms | 500ms |
| Toggle Complete | <50ms | 500ms |
| Update Description | <50ms | 500ms |
| Delete Task | <50ms | 500ms |
| Menu Display | Instant | 100ms |

**Note**: All targets easily achievable with in-memory storage and <100 tasks

---

## Testing Checklist

### Functional Tests

- [ ] All menu options display correctly
- [ ] Invalid menu choice handled gracefully
- [ ] View tasks shows empty state message
- [ ] Add task with valid description succeeds
- [ ] Add task with empty description fails
- [ ] Add task with 500-char description succeeds
- [ ] Add task with 501-char description fails
- [ ] Toggle task to complete shows checkmark
- [ ] Toggle task to incomplete removes checkmark
- [ ] Update task with valid description succeeds
- [ ] Update task with empty description fails
- [ ] Update task preserves completion status
- [ ] Delete task with confirmation succeeds
- [ ] Delete task with cancellation preserves task
- [ ] Delete non-existent task shows error
- [ ] Invalid task ID format shows error
- [ ] Exit displays farewell message

### Edge Cases

- [ ] Add 100 tasks (performance check)
- [ ] Delete all tasks then view (empty state)
- [ ] Rapid sequence: add, toggle, update, delete
- [ ] Description with special characters (quotes, unicode)
- [ ] Description with only whitespace (should be rejected)
- [ ] Terminal window narrower than description (truncation)

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-12-05 | Initial contract definition for Phase I MVP |

---

## Related Documents

- [spec.md](../spec.md) - Feature specification
- [data-model.md](../data-model.md) - Task entity definition
- [plan.md](../plan.md) - Implementation plan
