# Manual Testing Notes

**Feature**: Basic Level - Core Essentials
**Date Started**: 2025-12-05

## Test Execution Records

Record manual test results here following acceptance scenarios from:
- `specs/001-basic-core-essentials/spec.md`
- `specs/001-basic-core-essentials/contracts/cli-operations.md`

### Format

```
## Test Session: [Date/Time]
**Tester**: [Name]
**Phase**: [Setup / US1 / US2 / US3 / US4 / Polish]

### Test Case: [Description]
- **Status**: [PASS / FAIL / BLOCKED]
- **Steps**: [What was done]
- **Expected**: [What should happen]
- **Actual**: [What actually happened]
- **Notes**: [Any observations]
```

---

## Acceptance Test Scenarios (from spec.md)

### User Story 1 - Add and View Tasks
- [ ] Add task with description "Buy groceries" → verify task appears with ID 1
- [ ] Add 3 tasks → verify all 3 displayed with correct IDs
- [ ] View empty list → verify "No tasks yet" message
- [ ] Try adding task with empty description → verify error message

### User Story 2 - Mark Tasks Complete
- [ ] Mark incomplete task as complete → verify status changes to [✓]
- [ ] Mark complete task as incomplete → verify status changes back to [ ]
- [ ] View mixed status tasks → verify visual distinction is clear

### User Story 3 - Update Task Details
- [ ] Update task "Buy milk" to "Buy milk and eggs" → verify description changes
- [ ] Try updating with empty description → verify error and original preserved
- [ ] Try updating non-existent task → verify error message

### User Story 4 - Delete Tasks
- [ ] Delete task from list with multiple tasks → verify only that task removed
- [ ] Try deleting non-existent task → verify error message
- [ ] Delete all tasks then view → verify empty state message

### Success Criteria Validation
- [ ] SC-001: Operations complete within 3 seconds
- [ ] SC-004: 100% success rate for valid inputs
- [ ] SC-005: Clear error messages for invalid inputs
- [ ] SC-006: Handle 100 tasks without degradation
- [ ] SC-007: 50 rapid consecutive operations without errors
- [ ] SC-008: New users understand operations in <5 minutes

---

## Intermediate Level - Organization & Usability Testing

**Feature**: Intermediate Level Enhancement
**Scenarios from**: `specs/002-intermediate-organization/spec.md`

### User Story 1 - Task Priorities
- [ ] Add task with priority "H" → verify task displays [H] indicator
- [ ] Add task without priority → verify default Medium ([M]) assigned
- [ ] Update task priority from M to H → verify indicator changes to [H]
- [ ] View tasks with mixed priorities → verify all indicators display correctly

### User Story 2 - Task Categories
- [ ] Add task with category "Work" → verify category displays
- [ ] Add task without category → verify default "General" assigned
- [ ] Update task category from "Personal" to "Work" → verify category changes
- [ ] View tasks with multiple categories → verify all categories display

### User Story 3 - Search and Filter
- [ ] Search keyword "meeting" → verify only matching tasks display
- [ ] Filter by status "incomplete" → verify only incomplete tasks display
- [ ] Filter by priority "High" → verify only High priority tasks display
- [ ] Filter by category "Work" → verify only Work category tasks display
- [ ] Combine filters (High + Work + incomplete) → verify only tasks matching all criteria display
- [ ] Search with no results → verify "No tasks match" message displays

### User Story 4 - Sort Tasks
- [ ] Sort by priority (High→Low) → verify High tasks first, then Medium, then Low
- [ ] Sort by category (A-Z) → verify tasks grouped alphabetically by category
- [ ] Sort by creation date (newest first) → verify most recent tasks appear first
- [ ] Sort by description (A-Z) → verify tasks ordered alphabetically
- [ ] Apply filter then sort → verify sort applies to filtered results only

### Success Criteria Validation (Intermediate Level)
- [ ] SC-001: Priority assignment within 3 seconds
- [ ] SC-002: Priority/category updates immediate, no errors
- [ ] SC-003: Search results within 1 second for 1000 tasks
- [ ] SC-004: Filter operations within 1 second
- [ ] SC-005: Combine 3 filter criteria successfully
- [ ] SC-006: Sort operations within 1 second
- [ ] SC-007: Search 100% accurate (no false positives/negatives)
- [ ] SC-008: 95% users filter by category within 2 minutes
- [ ] SC-009: Handle 500 tasks without degradation
- [ ] SC-010: All Basic Level operations work with new attributes
- [ ] SC-011: Complete realistic workflow within 5 minutes
- [ ] SC-012: Error messages guide users 100% of time

---

*Test results to be recorded below as implementation progresses*
