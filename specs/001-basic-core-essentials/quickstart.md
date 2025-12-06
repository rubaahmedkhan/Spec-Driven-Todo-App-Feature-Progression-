# Quickstart Guide: Todo App - Basic Level

**Feature**: 001-basic-core-essentials
**Date**: 2025-12-05
**Version**: 1.0

## Overview

This guide will help you set up and start using the Todo App in under 5 minutes. The app runs in your terminal and helps you track tasks during a work session.

## Prerequisites

- **Python 3.13+** installed on your system
- **UV** (Python environment manager) installed
- Terminal/Command Prompt access

### Check Prerequisites

```bash
# Check Python version (should be 3.13 or higher)
python --version

# Check UV installation
uv --version
```

**Don't have UV?** Install it:
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Installation

### 1. Clone or Download Repository

```bash
cd /path/to/your/projects
git clone <repository-url> todo-app
cd todo-app
```

### 2. Set Up Python Environment

```bash
# Create virtual environment
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
```

### 3. Verify Installation

```bash
# Check that Python is using the virtual environment
which python    # macOS/Linux
where python    # Windows

# Should show path inside .venv directory
```

## Running the App

### Start the Application

```bash
python src/main.py
```

You'll see the main menu:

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

## Quick Tutorial

### Add Your First Task

1. Select option `2` (Add new task)
2. Type your task description: `Buy groceries`
3. Press Enter

You'll see:
```
✓ Task added successfully! (ID: 1)
```

### View Your Tasks

1. Select option `1` (View all tasks)

You'll see:
```
=====================================
           Your Tasks
=====================================

[1] [ ] Buy groceries

Total: 1 task (0 complete, 1 incomplete)
```

### Mark a Task Complete

1. Select option `3` (Mark task complete/incomplete)
2. Enter task ID: `1`
3. Press Enter

You'll see:
```
✓ Task 1 marked as complete: "Buy groceries"
```

View tasks again to see the checkmark:
```
[1] [✓] Buy groceries
```

### Update a Task

1. Select option `4` (Update task description)
2. Enter task ID: `1`
3. Enter new description: `Buy groceries and eggs`
4. Press Enter

You'll see:
```
✓ Task 1 updated successfully
Old: "Buy groceries"
New: "Buy groceries and eggs"
```

### Delete a Task

1. Select option `5` (Delete task)
2. Enter task ID: `1`
3. Confirm deletion: `y`

You'll see:
```
✓ Task 1 deleted successfully: "Buy groceries and eggs"
```

### Exit the App

1. Select option `6` (Exit)

You'll see:
```
Thank you for using Todo App. All tasks have been cleared from memory.
Goodbye!
```

**Important**: All tasks are stored in memory only. When you exit, all tasks are lost.

## Common Tasks

### Managing Multiple Tasks

```
# Add several tasks
2 → "Write report"
2 → "Call dentist"
2 → "Review code"

# View all tasks (option 1)
[1] [ ] Write report
[2] [ ] Call dentist
[3] [ ] Review code

# Mark first task complete
3 → 1

# View progress (option 1)
[1] [✓] Write report
[2] [ ] Call dentist
[3] [ ] Review code

Total: 3 tasks (1 complete, 2 incomplete)
```

### Correcting Mistakes

**Typo in task description?**
```
# Use Update (option 4)
4 → Task ID → New description
```

**Wrong task added?**
```
# Use Delete (option 5)
5 → Task ID → y (confirm)
```

**Accidentally marked complete?**
```
# Toggle again (option 3)
3 → Task ID
# Status toggles back to incomplete
```

## Tips & Best Practices

### Writing Good Task Descriptions

✅ **Good**:
- "Buy groceries for dinner"
- "Review pull request #123"
- "Schedule dentist appointment for next week"

❌ **Avoid**:
- Empty descriptions (rejected by app)
- Too vague: "Do stuff"
- Too long: >500 characters (rejected by app)

### Task Management Workflow

**1. Morning**: Add your daily tasks
```
2 → "Review emails"
2 → "Team standup at 10am"
2 → "Finish project documentation"
```

**2. Throughout Day**: Mark tasks complete as you finish
```
3 → 1  (Review emails done)
3 → 2  (Standup done)
```

**3. End of Day**: Review what's left
```
1  (View remaining tasks)
```

**4. Next Session**: Start fresh (tasks don't persist)

### Keyboard Efficiency

- Keep terminal window open all day
- Switch to it quickly with Alt+Tab (Windows) or Cmd+Tab (macOS)
- Use number keys (1-6) for fast navigation
- No mouse needed!

## Troubleshooting

### "Command not found: python"

**Solution**: Try `python3` instead of `python`
```bash
python3 src/main.py
```

### Virtual environment not activating

**Windows PowerShell Execution Policy**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then retry activation:
```powershell
.venv\Scripts\activate
```

### "Error: Task description cannot be empty"

**Cause**: You pressed Enter without typing anything

**Solution**: Type a description before pressing Enter

### "Error: Task with ID X not found"

**Cause**: Task ID doesn't exist (maybe already deleted)

**Solution**: View all tasks (option 1) to see valid IDs

### App crashes or freezes

**Solution**: Exit with Ctrl+C and restart
```bash
python src/main.py
```

All tasks will be lost (expected behavior for Phase I)

## Limitations (Phase I)

### What You CAN'T Do Yet

❌ **Persistence**: Tasks don't save between sessions
- Solution: Intended behavior for Phase I. Use external notes for long-term storage.

❌ **Search/Filter**: No way to search tasks
- Coming in Intermediate Level features

❌ **Categories/Tags**: All tasks in one list
- Coming in Intermediate Level features

❌ **Due Dates**: No deadline tracking
- Coming in Advanced Level features

❌ **Priority Levels**: No high/medium/low priority
- Coming in Intermediate Level features

### What You CAN Do

✅ Add unlimited tasks (tested up to 100)
✅ View all tasks in creation order
✅ Mark tasks complete/incomplete
✅ Update task descriptions
✅ Delete tasks you no longer need
✅ Use during work session without persistence

## Performance Notes

### Expected Performance

- **Instant** operations for up to 20 tasks
- **<1 second** for up to 100 tasks
- **Tested** with 50 rapid operations without issues

### If App Feels Slow

1. **Check task count**: View all tasks (option 1)
2. **Clean up**: Delete completed tasks (option 5)
3. **Restart**: Exit (6) and reopen

## Next Steps

### After Mastering Basics

1. **Track daily work tasks** for a full week
2. **Measure productivity** (tasks completed per day)
3. **Identify patterns** (what times are you most productive?)

### Future Features (Coming Soon)

**Phase II - Intermediate Level**:
- Search and filter tasks
- Categories and tags
- Sort by different criteria
- Task priorities

**Phase III - Advanced Level**:
- Due dates and reminders
- Recurring tasks
- Persistence between sessions

## Support

### Getting Help

1. **Check this guide** for common solutions
2. **Review error messages** - they tell you what went wrong
3. **Restart the app** - fixes most issues (tasks will be lost)

### Known Issues

- Tasks lost on exit (by design, not a bug)
- Long descriptions (>60 chars) truncated in list view
  - Full description visible during update/delete
- Windows console may not display ✓/✗ symbols correctly
  - Functionality unaffected, just visual

## Summary Cheat Sheet

| Action | Menu Option | Shortcut |
|--------|-------------|----------|
| View all tasks | 1 | After each operation |
| Add task | 2 | Type description |
| Toggle complete | 3 | Enter task ID |
| Update task | 4 | Enter task ID, then new text |
| Delete task | 5 | Enter task ID, confirm with `y` |
| Exit app | 6 | All tasks lost |

**Remember**: This is a **session-based** tool. Perfect for daily task tracking, not long-term storage.

---

**Version**: 1.0 | **Date**: 2025-12-05 | **Feature**: 001-basic-core-essentials
