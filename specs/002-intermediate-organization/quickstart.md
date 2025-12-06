# Quickstart Guide: Intermediate Level Features

**Feature**: 002-intermediate-organization
**Date**: 2025-12-05
**Purpose**: User-friendly guide for priorities, categories, search/filter, and sort features

---

## What's New in Intermediate Level

Welcome to the enhanced Todo App! This update adds powerful organization features to help you manage larger task lists efficiently:

- **Priorities** (High/Medium/Low) - Focus on what matters most
- **Categories** (Work, Personal, Home, etc.) - Group related tasks
- **Search & Filter** - Find tasks quickly in large lists
- **Sort Options** - View tasks in the order that makes sense for you

---

## Quick Start (5-Minute Tutorial)

### Step 1: Add Your First Organized Task

1. Select **option 2** (Add new task)
2. Enter description: "Team meeting at 2pm"
3. Enter priority: "H" (for High)
4. Enter category: "Work"

**Result**: Task created with High priority in Work category

**Tip**: Press Enter at priority/category prompts to use defaults (Medium priority, General category)

---

### Step 2: View Your Tasks with Priorities

1. Select **option 1** (View all tasks)

You'll see:
```
[1] [H] [Work] [ ] Team meeting at 2pm
```

**Format**: `[ID] [Priority] [Category] [Status] Description`

- **[H]** = High priority
- **[M]** = Medium priority
- **[L]** = Low priority
- **[✓]** = Complete
- **[ ]** = Incomplete

---

### Step 3: Update a Task's Priority

1. Select **option 6** (Update task priority)
2. Enter task ID: "1"
3. Enter new priority: "M" (for Medium)

**Result**: Priority changed from High to Medium

**When to use**: Task becomes less urgent or more urgent

---

### Step 4: Filter Tasks by Category

1. Select **option 8** (Search and filter)
2. Select **option 4** (Filter by category)
3. Enter: "Work"
4. Select **option 5** (Apply filters)

**Result**: Only Work category tasks displayed

**When to use**: Focus on one area of life (work vs. personal vs. home)

---

### Step 5: Sort by Priority

1. Select **option 9** (Sort tasks)
2. Select **option 1** (Sort by priority: High → Low)

**Result**: High priority tasks appear first, then Medium, then Low

**When to use**: Prioritize your day by tackling urgent tasks first

---

## Feature Details

### Priorities (High, Medium, Low)

**Why use priorities?**
- Focus on urgent/important tasks first
- Visualize workload at a glance
- Organize tasks by urgency

**How to set priority**:
- When adding task: Enter "H", "M", or "L" (or "High", "Medium", "Low")
- Update later: Option 6 (Update task priority)
- Default: Medium (if you press Enter without choosing)

**Priority Indicators**:
- `[H]` = High (urgent, do today)
- `[M]` = Medium (normal priority)
- `[L]` = Low (can wait)

---

### Categories (Work, Personal, Home, etc.)

**Why use categories?**
- Group related tasks together
- Switch contexts easily (work vs. personal)
- Filter to focus on one area

**How to set category**:
- When adding task: Enter any category name (max 20 characters)
- Update later: Option 7 (Update task category)
- Default: "General" (if you press Enter without choosing)

**Category Tips**:
- Use consistent names: "Work" not "work" or "WORK"
- Keep it short: "Shop" instead of "Shopping List"
- Examples: Work, Personal, Home, Shopping, Health, Finance

**No category management needed** - just type a category name and it's created automatically

---

### Search and Filter

**Access**: Option 8 (Search and filter tasks)

**Filter Options**:
1. **Search by keyword** - Find tasks containing specific text
   - Example: Search "meeting" finds "Team meeting" and "Meeting notes"
   - Case-insensitive (finds "meeting", "Meeting", "MEETING")

2. **Filter by status** - Show complete, incomplete, or all
   - Complete only: See what you've accomplished
   - Incomplete only: Focus on what needs doing

3. **Filter by priority** - Show High, Medium, Low, or all
   - High only: Focus on urgent tasks
   - Combines with other filters

4. **Filter by category** - Show tasks from one category
   - Example: Filter "Work" shows only work tasks
   - Combines with other filters

**Combining Filters**:
- Set multiple filters (keyword + status + priority + category)
- Tasks must match ALL filters (AND logic)
- Example: High priority + Work category + Incomplete = urgent unfinished work tasks

**Clear Filters**: Option 6 in filter menu clears all filters

---

### Sort Options

**Access**: Option 9 (Sort tasks)

**Sort Options**:
1. **By Priority** (High → Low or Low → High)
   - Use when: You want to tackle urgent tasks first

2. **By Category** (A-Z or Z-A)
   - Use when: You want to see all tasks in one category together

3. **By Creation Date** (newest first or oldest first)
   - Use when: You want to see recently added tasks

4. **By Description** (A-Z or Z-A)
   - Use when: You're looking for a task alphabetically

**Sort Persistence**:
- Your selected sort stays active until you clear it or restart the app
- Affects all views (including filtered results)

**Clear Sort**: Option 9 in sort menu returns to default (creation order)

---

## Common Workflows

### Workflow 1: Daily Work Planning

**Goal**: Focus on high-priority work tasks

1. Select option 8 (Search and filter)
2. Filter by priority: High
3. Filter by category: Work
4. Filter by status: Incomplete
5. Apply filters
6. You see: Urgent unfinished work tasks

**When finished**: Mark tasks complete (option 3)

---

### Workflow 2: Weekly Review

**Goal**: See what you accomplished

1. Select option 8 (Search and filter)
2. Filter by status: Complete
3. Apply filters
4. You see: All completed tasks

**Optional**: Delete old completed tasks (option 5)

---

### Workflow 3: Context Switching

**Goal**: Switch from work tasks to personal tasks

1. Select option 8 (Search and filter)
2. Filter by category: Personal
3. Filter by status: Incomplete
4. Apply filters
5. You see: Unfinished personal tasks

---

### Workflow 4: Category Overview

**Goal**: Review all tasks in a category

1. Select option 9 (Sort tasks)
2. Sort by category (A-Z)
3. Select option 1 (View all tasks)
4. You see: Tasks grouped by category alphabetically

---

## Troubleshooting

### Problem: "Invalid priority" error

**Cause**: Entered priority not recognized

**Solution**: Use H, M, or L (or High, Medium, Low)
- Correct: "H", "h", "High", "high"
- Incorrect: "Urgent", "1", "Top"

---

### Problem: "Category must be 20 characters or less"

**Cause**: Category name too long

**Solution**: Shorten category name
- Too long: "Shopping and Errands"
- Good: "Shopping"

---

### Problem: Filter returns no results

**Cause**: Too many filters active, no tasks match all criteria

**Solutions**:
1. Clear all filters (option 6 in filter menu)
2. Remove some filter criteria
3. Broaden filters (e.g., change from "High only" to "All priorities")

---

### Problem: Can't see recent task in filtered view

**Cause**: Task doesn't match active filter criteria

**Solution**: Check your filters (displayed at top of results)
- Option: Clear filters to see all tasks

---

### Problem: Sort not working

**Cause**: May have forgotten to view tasks after setting sort

**Solution**: After selecting sort, go to option 1 (View all tasks)

---

## Tips for Power Users

### Tip 1: Use Short Priority Inputs
Type "H", "M", "L" instead of "High", "Medium", "Low" for speed.

### Tip 2: Consistent Category Names
Decide on category names early and stick to them:
- Use "Work" always, not sometimes "Work" and sometimes "Job"
- Prevents splitting tasks across similar categories

### Tip 3: Default for Quick Entry
Press Enter at priority/category prompts for quick task entry.
Change priority/category later if needed (options 6-7).

### Tip 4: Filter Before Sorting
Set filters first (option 8), then sort (option 9), then view (option 1).
Order matters: filter reduces list, sort organizes filtered results.

### Tip 5: Daily Sort Routine
Start each day with: Sort by priority (High → Low) + Filter by incomplete.
See your most urgent unfinished tasks at the top.

### Tip 6: Categorize Everything
Even simple tasks benefit from categories.
"Buy milk" in "Shopping" category is easier to find than in "General".

### Tip 7: Regular Cleanup
Periodically:
1. Filter by complete tasks
2. Delete old completed tasks (option 5)
3. Keeps list manageable

---

## Performance Notes

**Designed for Large Lists**:
- Tested with 1000 tasks
- All operations (search, filter, sort) complete in under 1 second
- No performance degradation with large lists

**Recommendation**: This app handles 100-500 tasks comfortably.

---

## Next Steps

After mastering Intermediate features, you're ready for:
- **Advanced Level** (future): Due dates, reminders, recurring tasks
- **Phase II** (future): Persistent storage (tasks saved between sessions)

---

## Quick Reference Card

### Menu Options
- **1**: View all tasks
- **2**: Add new task (with priority/category)
- **3**: Mark complete/incomplete
- **4**: Update description
- **5**: Delete task
- **6**: Update priority
- **7**: Update category
- **8**: Search and filter
- **9**: Sort tasks
- **10**: Exit

### Priority Shortcuts
- **H** or **High** = High priority
- **M** or **Medium** = Medium priority (default)
- **L** or **Low** = Low priority

### Default Values
- **Priority**: Medium (if you press Enter)
- **Category**: General (if you press Enter)
- **Sort**: Creation order, oldest first

### Display Format
`[ID] [Priority] [Category] [Status] Description`

Example: `[1] [H] [Work] [ ] Team meeting`

---

## Getting Help

**Within the app**: Menu options are numbered 1-10, follow prompts

**Error messages**: Read carefully - they explain how to fix the problem

**Practice**: Try different filters and sorts to see how they work

---

## Summary

You now know how to:
- ✅ Set priorities (High/Medium/Low) for urgency
- ✅ Organize tasks into categories (Work, Personal, etc.)
- ✅ Search tasks by keyword
- ✅ Filter by status, priority, and category
- ✅ Sort tasks by different criteria
- ✅ Combine filters and sorts for powerful task management

**Estimated learning time**: 5 minutes for basics, 15 minutes to master all features

**Happy organizing!** 🎯
