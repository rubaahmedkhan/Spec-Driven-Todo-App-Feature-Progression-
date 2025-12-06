# Quick Start Guide: Advanced Intelligent Features

**Feature**: Due Dates & Recurring Tasks
**Branch**: 003-advanced-intelligent-features
**Last Updated**: 2025-12-06

## Overview

This guide helps you quickly start using due dates, reminders, and recurring tasks in the Todo App. These features help you manage deadlines and automate repetitive tasks.

---

## What's New

### 1. Due Dates
Set deadlines for your tasks and see when they're due.

### 2. Visual Reminders
Automatically see which tasks are OVERDUE, DUE TODAY, or UPCOMING.

### 3. Recurring Tasks
Create tasks that automatically repeat daily, weekly, or monthly.

### 4. Startup Notifications
Get notified about overdue and due-today tasks when you start the app.

---

## Quick Examples

### Example 1: Add Task with Due Date

**Scenario**: You need to submit a report by December 15th.

```
> python main.py

1. View Tasks
2. Add Task
3. Mark Complete/Incomplete
...
10. Exit

Enter choice: 2

Enter task description: Submit quarterly report
Enter priority (H/M/L) or press Enter for Medium: H
Enter category or press Enter for General: Work
Enter due date (YYYY-MM-DD) or press Enter to skip: 2025-12-15
Enter recurrence (None/Daily/Weekly/Monthly) or press Enter for None:

✓ Task added successfully! (ID: 5)
```

**Result**:
```
[5] [H] [Work] [ ] Submit quarterly report [DUE: 2025-12-15]
```

---

### Example 2: Create Daily Recurring Task

**Scenario**: You want to exercise every day.

```
Enter task description: Morning exercise
Enter priority (H/M/L) or press Enter for Medium: M
Enter category or press Enter for General: Personal
Enter due date (YYYY-MM-DD) or press Enter to skip: 2025-12-07
Enter recurrence (None/Daily/Weekly/Monthly) or press Enter for None: Daily

✓ Task added successfully! (ID: 7)
```

**When you mark it complete**:
```
Enter choice: 3
Enter task ID: 7

✓ Task 7 marked as complete. Next instance created: Task 12 due 2025-12-08
```

**Result**: Task 7 stays complete, but Task 12 is created automatically for tomorrow!

---

### Example 3: View Tasks with Reminders

**Scenario**: Check your task list and see due date indicators.

```
Enter choice: 1

=== YOUR TASKS ===

[5] [H] [Work] [ ] Submit quarterly report [DUE: 2025-12-15] [UPCOMING]
[7] [M] [Personal] [✓] Morning exercise [DUE: 2025-12-07]
[9] [H] [Work] [ ] Pay invoice [DUE: 2025-12-01] [OVERDUE]
[12] [M] [Personal] [ ] Morning exercise [DUE: 2025-12-08] [DUE TODAY] [Repeats: Daily]

Total tasks: 4 (2 complete, 2 incomplete)
```

---

### Example 4: Startup Notification

**Scenario**: You start the app with overdue and due-today tasks.

```
> python main.py

==================================================
⚠️  TASK REMINDERS
  • 1 task(s) OVERDUE
  • 1 task(s) DUE TODAY
==================================================

MAIN MENU
1. View Tasks
...
```

---

## Feature Walkthroughs

### Setting Due Dates

**When adding a new task**:
1. Follow normal prompts (description, priority, category)
2. At "Enter due date (YYYY-MM-DD) or press Enter to skip:"
   - Enter a date like `2025-12-25` to set due date
   - Press Enter to skip (no due date)

**Valid date format**: YYYY-MM-DD (year-month-day)
- ✅ `2025-12-25` (December 25, 2025)
- ✅ `2026-01-01` (January 1, 2026)
- ❌ `12/25/2025` (wrong format)
- ❌ `25-12-2025` (wrong format)

**Updating due dates**:
- Use the "Update Task" menu option
- Option to change or remove due date

---

### Understanding Due Date Indicators

Your tasks display status indicators based on the current date:

| Indicator | Meaning | When Shown |
|-----------|---------|------------|
| `[OVERDUE]` | Task is past due | Due date has passed and task is incomplete |
| `[DUE TODAY]` | Task is due today | Due date is today and task is incomplete |
| `[UPCOMING]` | Task is due soon | Due date is within 3 days and task is incomplete |
| (none) | Task is not urgent | Due date is more than 3 days away, completed, or no due date |

**Important**: Completed tasks never show overdue indicators.

---

### Creating Recurring Tasks

**Recurrence options**:
- **None**: Task doesn't repeat (default)
- **Daily**: Task repeats every day
- **Weekly**: Task repeats every 7 days
- **Monthly**: Task repeats every 30 days

**How to create**:
1. Add task normally
2. Set a due date (recommended for recurring tasks)
3. At "Enter recurrence" prompt:
   - Type `Daily`, `Weekly`, or `Monthly`
   - Or use shortcuts: `D`, `W`, `M`
   - Press Enter for no recurrence

**What happens when you complete a recurring task**:
1. Original task is marked complete
2. New task is created automatically
3. New task has same description, priority, category, and recurrence
4. New task's due date is calculated:
   - Daily: Tomorrow
   - Weekly: 7 days from original due date
   - Monthly: 30 days from original due date

---

### Use Cases for Recurring Tasks

**Daily recurrence**:
- Morning routines
- Exercise
- Daily standups
- Medication reminders

**Weekly recurrence**:
- Weekly reports
- Team meetings
- Grocery shopping
- Cleaning tasks

**Monthly recurrence**:
- Bill payments
- Monthly reviews
- Subscription renewals
- Car maintenance

---

## Common Workflows

### Workflow 1: Project Deadline

**Goal**: Track a project with a hard deadline.

1. Add task with due date
   ```
   Description: Finish client presentation
   Priority: High
   Category: Work
   Due date: 2025-12-20
   Recurrence: None
   ```

2. View tasks to see reminder status as deadline approaches

3. Complete task when done

---

### Workflow 2: Daily Habit Tracking

**Goal**: Build a daily habit (e.g., reading 30 minutes).

1. Create daily recurring task
   ```
   Description: Read for 30 minutes
   Priority: Medium
   Category: Personal
   Due date: (today's date)
   Recurrence: Daily
   ```

2. Each day, mark task complete
   - Old task stays in completed state
   - New task appears for tomorrow

3. Track your streak by viewing completed tasks

---

### Workflow 3: Bill Payment Reminder

**Goal**: Remember monthly bills without manual re-entry.

1. Create monthly recurring task
   ```
   Description: Pay rent
   Priority: High
   Category: Finance
   Due date: 2025-12-01 (first of month)
   Recurrence: Monthly
   ```

2. Get OVERDUE notification if you forget

3. Mark complete when paid
   - Next month's task auto-creates

---

## Tips & Best Practices

### ✅ DO

- **Set realistic due dates**: Give yourself enough time to complete tasks
- **Use recurring tasks for routines**: Automate repetitive tasks
- **Check startup notifications**: Review overdue/due-today tasks first
- **Combine with priorities**: High-priority + DUE TODAY = act immediately
- **Use categories with recurring tasks**: Group daily tasks by category (e.g., Health, Work)

### ❌ DON'T

- **Don't set too many recurring tasks**: Can overwhelm your list
- **Don't ignore OVERDUE indicators**: Address overdue tasks or adjust due dates
- **Don't rely on complex patterns**: Use simple daily/weekly/monthly only (Phase I limitation)
- **Don't expect persistence**: Tasks reset when app closes (Phase I in-memory storage)

---

## Troubleshooting

### Problem: "Invalid date format" error

**Cause**: Date not in YYYY-MM-DD format

**Solution**: Use format YYYY-MM-DD
- ✅ `2025-12-25`
- ❌ `12/25/2025` or `25-12-2025`

---

### Problem: Recurring task not generating next instance

**Cause**: Task might not have recurrence pattern set

**Solution**:
1. View task details - check if `[Repeats: ...]` is shown
2. If not shown, task has no recurrence
3. Update task to add recurrence pattern

---

### Problem: Completed task shows OVERDUE indicator

**This shouldn't happen**: Completed tasks never show overdue indicators (FR-011)

**If you see this**:
1. Check task completion status
2. Report as bug (violates spec requirement)

---

### Problem: Too many overdue tasks

**Cause**: Haven't been completing or updating tasks

**Solutions**:
- **Option 1**: Complete the tasks
- **Option 2**: Update due dates to realistic future dates
- **Option 3**: Delete tasks that are no longer relevant

---

## FAQs

**Q: Can I set due times (not just dates)?**
A: No, Phase I supports date-only due dates. Tasks are due for the entire day.

**Q: Can I create custom recurrence patterns (e.g., every other week)?**
A: No, Phase I supports only Daily, Weekly, and Monthly recurrence.

**Q: Do recurring tasks generate automatically on their due date?**
A: No, they generate when you mark the current instance complete, not on the due date.

**Q: Can I stop a recurring task from repeating?**
A: Yes, update the task and change recurrence to "None".

**Q: What happens if I delete a recurring task?**
A: Only that specific task is deleted. Future instances (which don't exist yet) are not affected.

**Q: Can I see history of completed recurring tasks?**
A: Yes, completed recurring tasks stay in your task list with their original due dates.

**Q: Do my tasks persist after closing the app?**
A: No, Phase I uses in-memory storage. Tasks are lost on app exit.

**Q: How do I remove a due date from a task?**
A: Use the update task menu option and press Enter when prompted for due date (leave blank).

---

## Next Steps

### Master the Basics
1. Create a few tasks with due dates
2. Try creating a daily recurring task
3. Watch for startup notifications

### Build Good Habits
1. Check your task list each morning
2. Address OVERDUE tasks first
3. Use recurring tasks for daily routines

### Learn More
- See `spec.md` for complete feature requirements
- See `data-model.md` for technical details
- See `contracts/task_service_contract.md` for API documentation

---

## Version History

- **2025-12-06**: Initial quickstart guide for Advanced Intelligent Features

## Support

For questions or issues with this feature, refer to:
- Feature specification: `specs/003-advanced-intelligent-features/spec.md`
- Implementation plan: `specs/003-advanced-intelligent-features/plan.md`
