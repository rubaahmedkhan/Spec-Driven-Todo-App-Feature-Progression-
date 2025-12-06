---
description: "Implementation tasks for Advanced Intelligent Features (Due Dates & Recurring Tasks)"
---

# Tasks: Advanced Intelligent Features

**Input**: Design documents from `/specs/003-advanced-intelligent-features/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/task_service_contract.md

**Tests**: Manual testing only (automated tests out of scope for Phase I per specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths use absolute references from project root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create new model and service modules needed for all user stories

**Duration Estimate**: ~15 minutes

- [X] T001 [P] Create Recurrence enum in src/models/recurrence.py
- [X] T002 [P] Create date_service module in src/services/date_service.py with pure helper functions

**Checkpoint**: New modules created and importable

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core model extensions that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

**Duration Estimate**: ~20 minutes

- [X] T003 Extend Task model in src/models/task.py to add due_date (Optional[date]) field
- [X] T004 Extend Task model in src/models/task.py to add recurrence_pattern (Recurrence) field with default NONE
- [X] T005 Update Task.__init__() in src/models/task.py to accept optional due_date and recurrence_pattern parameters

**Checkpoint**: Foundation ready - Task model supports temporal fields, user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Due Date Management (Priority: P1) 🎯 MVP

**Goal**: Users can set deadlines for tasks and see when tasks are due

**Independent Test**: Create tasks with various due dates (today, tomorrow, next week, past dates) and verify they display correctly in the task list

**Why This Is MVP**: This is the foundation for all time-based features. Provides immediate value by helping users track deadlines.

**Duration Estimate**: ~45 minutes

### Service Layer for User Story 1

- [X] T006 [P] [US1] Implement validate_due_date() function in src/services/task_service.py
- [X] T007 [P] [US1] Extend add_task() function in src/services/task_service.py to accept optional due_date parameter
- [X] T008 [P] [US1] Implement update_task_due_date() function in src/services/task_service.py
- [X] T009 [US1] Update Task.__str__() method in src/models/task.py to display due date when present

### CLI Layer for User Story 1

- [X] T010 [US1] Add due date prompt to add_task menu in src/cli/menu.py
- [X] T011 [US1] Add due date update option to update_task menu in src/cli/menu.py
- [X] T012 [US1] Add due date display to view_tasks in src/cli/menu.py

### Manual Testing for User Story 1

**Test Scenarios** (execute these manually via CLI):

1. **Add task with valid due date**:
   - Description: "Submit report"
   - Due date: "2025-12-15"
   - Expected: Task created with due date displayed as [DUE: 2025-12-15]

2. **Add task without due date**:
   - Description: "Review notes"
   - Due date: (press Enter to skip)
   - Expected: Task created with no due date shown

3. **Invalid date format**:
   - Description: "Pay bill"
   - Due date: "12/25/2025"
   - Expected: Error message "Invalid date format. Please use YYYY-MM-DD (e.g., 2025-12-25)"

4. **Update task due date**:
   - Select existing task
   - Change due date to "2025-12-20"
   - Expected: Task updated with new due date

5. **Remove task due date**:
   - Select task with due date
   - Press Enter (empty) when prompted for new due date
   - Expected: Due date removed from task

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add, view, and update due dates.

---

## Phase 4: User Story 2 - Due Date Reminders and Notifications (Priority: P2)

**Goal**: Users are reminded about upcoming and overdue tasks through visual indicators and startup notifications

**Independent Test**: Create tasks with various due dates and verify that appropriate status indicators (OVERDUE, DUE TODAY, UPCOMING) appear when viewing the task list

**Dependencies**: User Story 1 (due dates must work first)

**Duration Estimate**: ~40 minutes

### Service Layer for User Story 2

- [X] T013 [P] [US2] Implement get_due_status() function in src/services/date_service.py
- [X] T014 [P] [US2] Implement get_startup_notification() function in src/services/date_service.py

### Model Layer for User Story 2

- [X] T015 [US2] Update Task.__str__() method in src/models/task.py to include due status indicator (OVERDUE, DUE TODAY, UPCOMING)

### CLI Layer for User Story 2

- [X] T016 [US2] Add startup notification display in src/cli/menu.py before main menu
- [X] T017 [US2] Ensure completed tasks don't show overdue indicators in Task.__str__() per FR-011

### Manual Testing for User Story 2

**Test Scenarios** (execute these manually via CLI):

1. **Overdue task display**:
   - Create task with due date: "2025-12-01" (past date)
   - Mark as incomplete
   - View task list
   - Expected: Task shows [OVERDUE] indicator

2. **Due today display**:
   - Create task with due date: (today's date)
   - View task list
   - Expected: Task shows [DUE TODAY] indicator

3. **Upcoming task display**:
   - Create task with due date: (2 days from today)
   - View task list
   - Expected: Task shows [UPCOMING] indicator

4. **Future task (no indicator)**:
   - Create task with due date: (10 days from today)
   - View task list
   - Expected: Task shows due date but NO status indicator

5. **Completed overdue task**:
   - Create task with due date: "2025-12-01"
   - Mark as complete
   - View task list
   - Expected: NO [OVERDUE] indicator (FR-011 requirement)

6. **Startup notification**:
   - Create 2 overdue tasks and 1 due-today task
   - Exit and restart application
   - Expected: See notification "⚠️ TASK REMINDERS • 2 task(s) OVERDUE • 1 task(s) DUE TODAY"

**Checkpoint**: At this point, User Story 2 should be fully functional. Users see visual indicators and startup notifications for time-sensitive tasks.

---

## Phase 5: User Story 3 - Recurring Task Creation (Priority: P3)

**Goal**: Users can create tasks that automatically repeat on a schedule (daily, weekly, monthly) without manual re-entry

**Independent Test**: Create recurring tasks with different frequencies (daily, weekly, monthly) and verify that new task instances are generated automatically when the current instance is marked complete

**Dependencies**: User Story 1 (due dates must work first)

**Duration Estimate**: ~50 minutes

### Service Layer for User Story 3

- [X] T018 [P] [US3] Implement validate_recurrence() function in src/services/task_service.py
- [X] T019 [P] [US3] Implement get_recurrence_interval() function in src/services/date_service.py
- [X] T020 [P] [US3] Extend add_task() function in src/services/task_service.py to accept optional recurrence_pattern parameter
- [X] T021 [US3] Implement _generate_recurring_task() helper function in src/services/task_service.py
- [X] T022 [US3] Extend toggle_task_complete() function in src/services/task_service.py to generate recurring task on completion

### Model Layer for User Story 3

- [X] T023 [US3] Update Task.__str__() method in src/models/task.py to display recurrence pattern when present (e.g., "Repeats: Daily")

### CLI Layer for User Story 3

- [X] T024 [US3] Add recurrence pattern prompt to add_task menu in src/cli/menu.py
- [X] T025 [US3] Update task completion message in src/cli/menu.py to indicate when recurring task instance is created

### Manual Testing for User Story 3

**Test Scenarios** (execute these manually via CLI):

1. **Create daily recurring task**:
   - Description: "Morning exercise"
   - Due date: (today's date)
   - Recurrence: "Daily"
   - Expected: Task created showing [Repeats: Daily]

2. **Complete daily recurring task**:
   - Mark the "Morning exercise" task complete
   - Expected:
     - Message: "Task X marked as complete. Next instance created: Task Y due (tomorrow's date)"
     - Original task stays complete
     - New task appears with due date of tomorrow

3. **Create weekly recurring task**:
   - Description: "Team meeting"
   - Due date: "2025-12-10"
   - Recurrence: "Weekly"
   - Expected: Task created showing [Repeats: Weekly]

4. **Complete weekly recurring task**:
   - Mark the "Team meeting" task complete
   - Expected: New task created with due date 7 days after original (2025-12-17)

5. **Create monthly recurring task**:
   - Description: "Pay rent"
   - Due date: "2025-12-01"
   - Recurrence: "Monthly"
   - Expected: Task created showing [Repeats: Monthly]

6. **Complete monthly recurring task**:
   - Mark the "Pay rent" task complete
   - Expected: New task created with due date 30 days after original (2025-12-31)

7. **Recurring task without initial due date** (Edge Case - FR-019):
   - Description: "Water plants"
   - Due date: (press Enter to skip)
   - Recurrence: "Daily"
   - Mark complete
   - Expected: New task gets due date of tomorrow (completion date + 1 day)

8. **Multiple rapid completions** (Edge Case):
   - Create daily recurring task
   - Mark complete
   - Immediately mark the new instance complete
   - Expected: Each completion generates new instance with progressive due dates

9. **Invalid recurrence input**:
   - Description: "Test task"
   - Recurrence: "yearly"
   - Expected: Error message "Invalid recurrence. Please enter: None (or N), Daily (or D), Weekly (or W), Monthly (or M)"

10. **Recurrence shortcuts**:
    - Test "D" → Daily, "W" → Weekly, "M" → Monthly
    - Expected: All shortcuts work correctly

**Checkpoint**: At this point, User Story 3 should be fully functional. Users can create recurring tasks that auto-generate on completion.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements, edge case handling, and integration verification

**Duration Estimate**: ~30 minutes

- [X] T026 [P] Verify Task model backward compatibility with existing tasks (no due_date, recurrence=NONE)
- [X] T027 [P] Test edge case: Update due date of recurring task manually (should affect next instance calculation)
- [X] T028 [P] Test edge case: Delete recurring task (only deletes that instance, not future ones)
- [X] T029 Test integration: Create task with priority, category, due date, and recurrence all set
- [X] T030 Test integration: Filter/search/sort with due dates and recurring tasks
- [X] T031 Verify performance: Create 100+ tasks with due dates and verify status calculation <100ms
- [X] T032 Verify startup notification appears within 2 seconds with many tasks

**Checkpoint**: All user stories complete, edge cases handled, performance validated

---

## Dependencies & Execution Strategy

### User Story Completion Order

```
Setup (Phase 1)
    ↓
Foundational (Phase 2) ← MUST complete first
    ↓
    ├─→ User Story 1 (P1) 🎯 MVP ← Start here for MVP
    │   ↓
    │   ├─→ User Story 2 (P2) ← Depends on US1
    │   │
    │   └─→ User Story 3 (P3) ← Depends on US1 (not US2)
    │
    ↓
Polish (Phase 6)
```

### MVP Delivery Strategy

**Minimum Viable Product**: User Story 1 only
- Delivers: Due date setting and display
- Value: Users can track task deadlines
- Time: ~80 minutes total (Setup + Foundation + US1)

**Incremental Releases**:
1. **MVP**: User Story 1 (due dates) → Immediately usable
2. **v2**: + User Story 2 (reminders) → Enhanced value
3. **v3**: + User Story 3 (recurring tasks) → Full feature set

### Parallel Execution Opportunities

**Within Each User Story**:
- Tasks marked [P] can run in parallel (different files, no dependencies)
- Example for US1:
  - T006, T007, T008 can all run in parallel (all touch task_service.py but different functions)
  - T009 (model layer) can run in parallel with service layer tasks

**Across User Stories** (after Foundation complete):
- User Story 1 and User Story 2: Cannot run in parallel (US2 depends on US1)
- User Story 1 and User Story 3: US3 depends on US1 for due dates
- User Story 2 and User Story 3: Can run in parallel AFTER US1 complete (US2 adds indicators, US3 adds recurrence)

**Recommended Approach**:
1. Complete Setup + Foundation serially (quick, foundational)
2. Complete User Story 1 fully (MVP)
3. Then parallelize: US2 and US3 can be developed concurrently by different developers

---

## Task Summary

**Total Tasks**: 32

**By Phase**:
- Phase 1 (Setup): 2 tasks
- Phase 2 (Foundation): 3 tasks
- Phase 3 (US1 - MVP): 7 tasks
- Phase 4 (US2): 5 tasks
- Phase 5 (US3): 8 tasks
- Phase 6 (Polish): 7 tasks

**By User Story**:
- User Story 1 (P1): 7 tasks
- User Story 2 (P2): 5 tasks
- User Story 3 (P3): 8 tasks
- Infrastructure: 12 tasks (Setup + Foundation + Polish)

**Parallel Opportunities**: 14 tasks marked [P] can run in parallel within their phases

**Independent Test Criteria**:
- US1: Create/view/update due dates → Verified by manual CLI testing
- US2: Visual indicators and startup notifications → Verified by creating tasks with various due dates
- US3: Recurring task auto-generation → Verified by completing recurring tasks and observing new instances

**Suggested MVP Scope**: Setup + Foundation + User Story 1 (12 total tasks, ~80 minutes)

---

## Implementation Notes

### Code Modification Scope

**Files to Modify** (3):
1. `src/models/task.py` - Extend Task class (T003-T005, T009, T015, T023)
2. `src/services/task_service.py` - Add validations and extend functions (T006-T008, T018, T020-T022)
3. `src/cli/menu.py` - Update UI prompts and displays (T010-T012, T016-T017, T024-T025)

**Files to Create** (2):
1. `src/models/recurrence.py` - Recurrence enum (T001)
2. `src/services/date_service.py` - Pure date calculation functions (T002, T013-T014, T019)

### Testing Approach

**Manual Testing Only**: Per specification, Phase I uses manual CLI testing
- Each user story includes detailed test scenarios
- Test scenarios cover acceptance criteria from spec.md
- Edge cases documented with expected behaviors

**Test Coverage**:
- US1: 5 test scenarios (valid dates, invalid formats, updates)
- US2: 6 test scenarios (all indicator states, startup notification)
- US3: 10 test scenarios (all recurrence patterns, edge cases)

### Quality Gates

Before marking each phase complete:
- ✅ All tasks in phase checked off
- ✅ Manual test scenarios executed successfully
- ✅ Independent test criteria verified
- ✅ No regressions in existing functionality (basic CRUD operations still work)

---

## Related Documentation

- **Specification**: `specs/003-advanced-intelligent-features/spec.md`
- **Implementation Plan**: `specs/003-advanced-intelligent-features/plan.md`
- **Research Findings**: `specs/003-advanced-intelligent-features/research.md`
- **Data Model**: `specs/003-advanced-intelligent-features/data-model.md`
- **Service Contracts**: `specs/003-advanced-intelligent-features/contracts/task_service_contract.md`
- **User Guide**: `specs/003-advanced-intelligent-features/quickstart.md`
