# CLI Operations Contract: Intermediate Level

**Feature**: 002-intermediate-organization
**Date**: 2025-12-05
**Purpose**: Define precise CLI interface contracts for priority, category, search, filter, and sort operations

---

## Overview

This document specifies the exact user interface for all Intermediate Level operations, including menu options, prompts, input formats, success messages, and error messages. All contracts extend the Basic Level CLI while maintaining backward compatibility.

---

## Menu Structure

### Main Menu (Enhanced)

```
=====================================
        Todo App - Main Menu
=====================================

1. View all tasks
2. Add new task
3. Mark task complete/incomplete
4. Update task description
5. Delete task
6. Update task priority           [NEW]
7. Update task category           [NEW]
8. Search and filter tasks        [NEW]
9. Sort tasks                     [NEW]
10. Exit

Enter your choice (1-10):
```

**Changes from Basic Level**:
- Option 6 replaces former "Exit" option
- Options 7-9 are new
- Option 10 is new "Exit" position

**Error Handling**:
- Invalid input (non-numeric, out of range): Display "✗ Invalid choice. Please enter a number between 1 and 10."
- Loop back to menu prompt

---

## Operation 1: View All Tasks (Enhanced)

### Contract

**Input**: None (menu selection "1")

**Output Format** (with priority and category):
```
=====================================
           Your Tasks
=====================================

[1] [H] [Work] [ ] Complete project report
[2] [M] [Personal] [✓] Buy groceries
[3] [L] [Home] [ ] Fix leaky faucet

Total: 3 tasks (1 complete, 2 incomplete)
```

**Empty State**:
```
=====================================
           Your Tasks
=====================================

No tasks yet. Add your first task to get started!

Total: 0 tasks
```

**Format Specification**:
- Task line: `[id] [priority] [category] [status] description`
- Priority: Single character - H (High), M (Medium), L (Low)
- Category: First 8 characters, truncated with no ellipsis
- Status: ✓ (complete) or space (incomplete)
- Description: Up to 45 characters, truncated with "..." if longer

**Display Order**:
- Default: Creation order (oldest first)
- If sort active: Sorted order based on user's last sort selection

**Changes from Basic Level**:
- Added `[priority]` and `[category]` indicators
- Description truncation reduced from 60 to 45 characters

---

## Operation 2: Add New Task (Enhanced)

### Contract

**Prompts**:
```
Enter task description: _
Enter priority (H/M/L) or press Enter for Medium: _
Enter category or press Enter for General: _
```

**Success Message**:
```
✓ Task added successfully! (ID: 5) [Priority: High, Category: Work]
```

**Input Validation**:

1. **Description** (existing validation):
   - Empty: "✗ Error: Task description cannot be empty"
   - >500 chars: "✗ Error: Description must be 500 characters or less (you entered 525)"

2. **Priority** (new validation):
   - Empty/Enter: Use default (Medium) - no error
   - Valid: "H", "h", "M", "m", "L", "l", "High", "high", "Medium", "medium", "Low", "low"
   - Invalid: "✗ Error: Invalid priority. Please enter H (High), M (Medium), or L (Low)."
   - Re-prompt: "Enter priority (H/M/L) or press Enter for Medium: _"

3. **Category** (new validation):
   - Empty/Enter: Use default ("General") - no error
   - Valid: 1-20 characters after trimming
   - >20 chars: "✗ Error: Category must be 20 characters or less (you entered 25)"
   - Re-prompt: "Enter category or press Enter for General: _"

**Examples**:

*Example 1: Full input*
```
Enter task description: Team meeting at 2pm
Enter priority (H/M/L) or press Enter for Medium: H
Enter category or press Enter for General: Work

✓ Task added successfully! (ID: 3) [Priority: High, Category: Work]
```

*Example 2: Defaults*
```
Enter task description: Buy milk
Enter priority (H/M/L) or press Enter for Medium: [Enter]
Enter category or press Enter for General: [Enter]

✓ Task added successfully! (ID: 4) [Priority: Medium, Category: General]
```

*Example 3: Invalid priority*
```
Enter task description: Important task
Enter priority (H/M/L) or press Enter for Medium: Urgent

✗ Error: Invalid priority. Please enter H (High), M (Medium), or L (Low).
Enter priority (H/M/L) or press Enter for Medium: H

Enter category or press Enter for General: Work

✓ Task added successfully! (ID: 5) [Priority: High, Category: Work]
```

**Changes from Basic Level**:
- Added priority prompt (optional, with default)
- Added category prompt (optional, with default)
- Success message includes priority and category confirmation

---

## Operation 6: Update Task Priority (NEW)

### Contract

**Prompts**:
```
Enter task ID to update priority: _
```

**If task found**, display current priority:
```
Current priority: Medium
Enter new priority (H/M/L): _
```

**Success Message**:
```
✓ Task priority updated successfully!
Old: Medium
New: High
```

**Error Messages**:

1. **Invalid ID format** (non-integer):
   ```
   ✗ Error: Please enter a valid task number
   ```

2. **Task not found**:
   ```
   ✗ Error: Task with ID 99 not found
   ```

3. **Invalid priority**:
   ```
   ✗ Error: Invalid priority. Please enter H (High), M (Medium), or L (Low).
   ```
   (Re-prompt: "Enter new priority (H/M/L): _")

**Example Flow**:
```
Enter task ID to update priority: 3
Current priority: Low
Enter new priority (H/M/L): H

✓ Task priority updated successfully!
Old: Low
New: High
```

---

## Operation 7: Update Task Category (NEW)

### Contract

**Prompts**:
```
Enter task ID to update category: _
```

**If task found**, display current category:
```
Current category: "Personal"
Enter new category: _
```

**Success Message**:
```
✓ Task category updated successfully!
Old: "Personal"
New: "Work"
```

**Error Messages**:

1. **Invalid ID format** (non-integer):
   ```
   ✗ Error: Please enter a valid task number
   ```

2. **Task not found**:
   ```
   ✗ Error: Task with ID 99 not found
   ```

3. **Empty category**:
   ```
   ✗ Error: Category cannot be empty
   ```
   (Re-prompt: "Enter new category: _")

4. **Category too long**:
   ```
   ✗ Error: Category must be 20 characters or less (you entered 25)
   ```
   (Re-prompt: "Enter new category: _")

**Example Flow**:
```
Enter task ID to update category: 2
Current category: "General"
Enter new category: Shopping

✓ Task category updated successfully!
Old: "General"
New: "Shopping"
```

---

## Operation 8: Search and Filter Tasks (NEW)

### Contract

**Filter Menu**:
```
=====================================
      Search and Filter Tasks
=====================================

Current filters: None

1. Search by keyword
2. Filter by status
3. Filter by priority
4. Filter by category
5. Apply filters and view results
6. Clear all filters
7. Return to main menu

Enter your choice (1-7): _
```

**Filter State Display** (when filters active):
```
Current filters: keyword="meeting", status=incomplete, priority=High, category=Work
```

### Sub-Operation 8.1: Search by Keyword

**Prompt**:
```
Enter search keyword (or press Enter to clear): _
```

**Feedback**:
- If keyword entered: "✓ Keyword filter set: 'meeting'"
- If Enter pressed: "✓ Keyword filter cleared"

**Case Sensitivity**: Case-insensitive matching

### Sub-Operation 8.2: Filter by Status

**Prompt**:
```
Filter by status:
  1. All tasks
  2. Complete only
  3. Incomplete only

Enter your choice (1-3): _
```

**Feedback**:
- Option 1: "✓ Status filter set: All tasks"
- Option 2: "✓ Status filter set: Complete only"
- Option 3: "✓ Status filter set: Incomplete only"
- Invalid: "✗ Invalid choice. Please enter 1, 2, or 3."

### Sub-Operation 8.3: Filter by Priority

**Prompt**:
```
Filter by priority:
  1. All priorities
  2. High only
  3. Medium only
  4. Low only

Enter your choice (1-4): _
```

**Feedback**:
- Option 1: "✓ Priority filter set: All priorities"
- Option 2: "✓ Priority filter set: High only"
- Option 3: "✓ Priority filter set: Medium only"
- Option 4: "✓ Priority filter set: Low only"
- Invalid: "✗ Invalid choice. Please enter 1, 2, 3, or 4."

### Sub-Operation 8.4: Filter by Category

**Prompt**:
```
Enter category name to filter (or press Enter for all): _
```

**Feedback**:
- If category entered: "✓ Category filter set: 'Work'"
- If Enter pressed: "✓ Category filter cleared (showing all)"

**Case Sensitivity**: Case-insensitive matching

### Sub-Operation 8.5: Apply Filters and View Results

**Display Format** (matches View All Tasks):
```
=====================================
        Filtered Results
=====================================

[3] [H] [Work] [ ] Complete project report
[5] [H] [Work] [ ] Team meeting

Total: 2 tasks (0 complete, 2 incomplete)
Filters: status=incomplete, priority=High, category=Work
```

**No Results**:
```
=====================================
        Filtered Results
=====================================

No tasks match the current filter criteria.

Try adjusting your filters:
  • Remove or modify keyword search
  • Change status filter
  • Expand priority or category filters

Filters: keyword="xyz", status=all, priority=High, category=Work
```

### Sub-Operation 8.6: Clear All Filters

**Feedback**:
```
✓ All filters cleared
```

**State Reset**: All filter criteria reset to "all" or empty

---

## Operation 9: Sort Tasks (NEW)

### Contract

**Sort Menu**:
```
=====================================
           Sort Tasks
=====================================

Current sort: Creation date (oldest first) [default]

1. Sort by priority (High → Medium → Low)
2. Sort by priority (Low → Medium → High)
3. Sort by category (A-Z)
4. Sort by category (Z-A)
5. Sort by creation date (newest first)
6. Sort by creation date (oldest first)
7. Sort by description (A-Z)
8. Sort by description (Z-A)
9. Clear sort (return to default)
10. Return to main menu

Enter your choice (1-10): _
```

**Feedback Examples**:
- Option 1: "✓ Tasks sorted by priority (High → Low)"
- Option 3: "✓ Tasks sorted by category (A-Z)"
- Option 5: "✓ Tasks sorted by creation date (newest first)"
- Option 9: "✓ Sort cleared. Tasks shown in creation order (oldest first)"
- Invalid: "✗ Invalid choice. Please enter a number between 1 and 10."

**Sort Persistence**:
- Selected sort remains active for entire session
- Affects all "View" and "Filter Results" displays
- Cleared on application restart
- Can be manually cleared via option 9

**Sort After Filtering**:
- Sort applies to filtered results
- Display shows: "Total: X tasks (Y complete, Z incomplete) | Sorted by: priority (High → Low) | Filters: category=Work"

**Current Sort Display** (when active):
```
Current sort: Priority (High → Low)
```

---

## Operation 10: Exit (Unchanged Position Changed)

### Contract

**Message**:
```
Thank you for using Todo App. All tasks have been cleared from memory.
Goodbye!
```

**Behavior**: Application terminates, session ends, all data lost

**Changes from Basic Level**: Menu option number changed from 6 to 10

---

## Error Handling Patterns

### Common Error Messages

| Error Type | Message | Recovery |
|------------|---------|----------|
| Invalid menu choice | "✗ Invalid choice. Please enter a number between X and Y." | Re-display menu |
| Invalid task ID format | "✗ Error: Please enter a valid task number" | Return to menu |
| Task not found | "✗ Error: Task with ID {id} not found" | Return to menu |
| Empty required field | "✗ Error: {field} cannot be empty" | Re-prompt |
| Field too long | "✗ Error: {field} must be {max} characters or less (you entered {actual})" | Re-prompt |
| Invalid priority | "✗ Error: Invalid priority. Please enter H (High), M (Medium), or L (Low)." | Re-prompt |
| No filter results | "No tasks match the current filter criteria. Try adjusting your filters..." | Display suggestions |

### Error Handling Principles

1. **Clear Guidance**: Error messages explain what went wrong AND how to fix it
2. **Re-prompting**: Invalid inputs re-prompt instead of aborting operation
3. **Graceful Degradation**: Operations fail safely, returning to menu rather than crashing
4. **User-Friendly**: Technical details (stack traces, exceptions) never shown to user

---

## Acceptance Test Cases

### Test Case 1: Add Task with Priority and Category

**Steps**:
1. Select option 2 (Add new task)
2. Enter description: "Complete project report"
3. Enter priority: "H"
4. Enter category: "Work"

**Expected**:
```
✓ Task added successfully! (ID: 1) [Priority: High, Category: Work]
```

**Verification**: View tasks shows `[1] [H] [Work] [ ] Complete project report`

---

### Test Case 2: Update Priority

**Setup**: Task 1 exists with Medium priority

**Steps**:
1. Select option 6 (Update task priority)
2. Enter task ID: "1"
3. Enter new priority: "H"

**Expected**:
```
Current priority: Medium
Enter new priority (H/M/L): H

✓ Task priority updated successfully!
Old: Medium
New: High
```

**Verification**: View tasks shows priority [H] for task 1

---

### Test Case 3: Filter by Multiple Criteria

**Setup**: 5 tasks exist with mixed priorities, categories, and statuses

**Steps**:
1. Select option 8 (Search and filter)
2. Select option 3 (Filter by priority) → option 2 (High only)
3. Select option 4 (Filter by category) → enter "Work"
4. Select option 2 (Filter by status) → option 3 (Incomplete only)
5. Select option 5 (Apply filters)

**Expected**:
- Display only High priority, Work category, incomplete tasks
- Show filter summary: "Filters: status=incomplete, priority=High, category=Work"
- If no matches: Show "No tasks match..." message

---

### Test Case 4: Sort by Priority

**Setup**: 3 tasks exist - Low, High, Medium priorities

**Steps**:
1. Select option 9 (Sort tasks)
2. Select option 1 (Sort by priority High → Low)

**Expected**:
```
✓ Tasks sorted by priority (High → Low)
```

**Verification**: View tasks shows High task first, then Medium, then Low

---

### Test Case 5: Invalid Priority Input

**Steps**:
1. Select option 2 (Add new task)
2. Enter description: "Test task"
3. Enter priority: "Urgent"

**Expected**:
```
✗ Error: Invalid priority. Please enter H (High), M (Medium), or L (Low).
Enter priority (H/M/L) or press Enter for Medium: _
```

**Recovery**: User can enter valid priority or press Enter for default

---

## Summary

### New Menu Options: 4
- Option 6: Update task priority
- Option 7: Update task category
- Option 8: Search and filter tasks
- Option 9: Sort tasks

### Enhanced Operations: 2
- Operation 1 (View): Shows priority and category
- Operation 2 (Add): Prompts for priority and category

### New Prompts: 12
- Priority input (add task)
- Category input (add task)
- Priority update prompt
- Category update prompt
- Keyword search prompt
- Status filter menu (3 options)
- Priority filter menu (4 options)
- Category filter prompt
- Sort menu (10 options)

### New Error Messages: 5
- Invalid priority
- Empty category
- Category too long
- No filter results
- Invalid filter/sort choices

### Backward Compatibility: ✅ Full
- Operations 1-5 maintain core functionality
- Exit moved from option 6 to option 10
- No breaking changes to existing workflows
