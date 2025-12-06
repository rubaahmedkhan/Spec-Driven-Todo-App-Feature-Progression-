---

description: "Task list for Basic Level - Core Essentials implementation"
---

# Tasks: Basic Level - Core Essentials

**Input**: Design documents from `/specs/001-basic-core-essentials/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No explicit test tasks included. This feature uses manual testing against acceptance scenarios defined in spec.md and contracts/cli-operations.md.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (as defined in plan.md)
- Tasks shown below use absolute paths where needed

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure: src/, src/models/, src/services/, src/cli/, tests/, tests/acceptance/
- [X] T002 [P] Create __init__.py files in src/, src/models/, src/services/, src/cli/
- [X] T003 [P] Initialize UV project with pyproject.toml for Python 3.13+
- [X] T004 [P] Create .gitignore with Python patterns (.venv/, __pycache__/, *.pyc)
- [X] T005 [P] Create tests/acceptance/ directory and tests/notes.md for manual test records

**Checkpoint**: Project structure ready - can begin foundational implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Create Task model class in src/models/task.py with attributes: id, description, is_complete, created_at
- [X] T007 Implement Task.__init__(task_id, description) method setting defaults (is_complete=False, created_at=now)
- [X] T008 Implement Task.toggle_complete() method to flip is_complete boolean
- [X] T009 Implement Task.update_description(new_description) method to replace description
- [X] T010 Implement Task.__str__() method returning formatted string: "[id] [✓/ ] description"
- [X] T011 Create TaskService class in src/services/task_service.py with module-level _tasks list and _next_id counter
- [X] T012 Implement validation function validate_description(description) in src/services/task_service.py returning (bool, str) tuple

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create new todo tasks and see them displayed in a list

**Independent Test**: Run CLI, add multiple tasks with different descriptions, verify they appear in displayed list. Delivers working todo app.

### Implementation for User Story 1

- [X] T013 [US1] Implement TaskService.add_task(description) in src/services/task_service.py
- [X] T014 [US1] Implement TaskService.get_all_tasks() in src/services/task_service.py returning list of Task instances
- [X] T015 [US1] Create CLI menu module in src/cli/menu.py with display_menu() function showing 6 options
- [X] T016 [US1] Implement get_menu_choice() function in src/cli/menu.py reading and validating user input (1-6)
- [X] T017 [US1] Implement view_all_tasks() function in src/cli/menu.py displaying all tasks or empty message
- [X] T018 [US1] Implement add_new_task() function in src/cli/menu.py prompting for description and calling TaskService
- [X] T019 [US1] Create main.py application entry point with menu loop (display, get choice, execute, repeat)
- [X] T020 [US1] Implement exit functionality in main.py displaying farewell message and terminating cleanly

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. This is the MVP - a working todo app.

**Manual Testing** (from spec.md acceptance scenarios):
- Add task with description "Buy groceries" → verify task appears with ID 1
- Add 3 tasks → verify all 3 displayed with correct IDs
- View empty list → verify "No tasks yet" message
- Try adding task with empty description → verify error message

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Users can mark tasks as complete or incomplete to track progress

**Independent Test**: Create tasks from US1, mark them complete/incomplete, verify status changes reflected in list view.

### Implementation for User Story 2

- [X] T021 [US2] Implement TaskService.toggle_task_complete(task_id) in src/services/task_service.py
- [X] T022 [US2] Implement TaskService.find_task_by_id(task_id) helper in src/services/task_service.py returning Task or None
- [X] T023 [US2] Implement toggle_task_complete() function in src/cli/menu.py prompting for ID and calling TaskService
- [X] T024 [US2] Add menu option 3 handler to main.py menu loop calling toggle_task_complete()
- [X] T025 [US2] Add completion status display to view_all_tasks() showing [✓] for complete, [ ] for incomplete

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can now track task completion.

**Manual Testing** (from spec.md acceptance scenarios):
- Mark incomplete task as complete → verify status changes to [✓]
- Mark complete task as incomplete → verify status changes back to [ ]
- View mixed status tasks → verify visual distinction is clear

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Users can modify task descriptions to correct mistakes or update details

**Independent Test**: Create tasks from US1, modify descriptions, verify changes persist in list view.

### Implementation for User Story 3

- [X] T026 [US3] Implement TaskService.update_task_description(task_id, new_description) in src/services/task_service.py
- [X] T027 [US3] Implement update_task_description() function in src/cli/menu.py with two-step prompt (ID, then description)
- [X] T028 [US3] Add current description display before prompting for new description in update_task_description()
- [X] T029 [US3] Add old/new description confirmation message after successful update
- [X] T030 [US3] Add menu option 4 handler to main.py menu loop calling update_task_description()

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can now fix task descriptions.

**Manual Testing** (from spec.md acceptance scenarios):
- Update task "Buy milk" to "Buy milk and eggs" → verify description changes
- Try updating with empty description → verify error and original preserved
- Try updating non-existent task → verify error message

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can remove tasks from their list to clean up completed or irrelevant items

**Independent Test**: Create tasks from US1, delete specific tasks, verify they no longer appear while other tasks remain.

### Implementation for User Story 4

- [X] T031 [US4] Implement TaskService.delete_task(task_id) in src/services/task_service.py
- [X] T032 [US4] Implement delete_task() function in src/cli/menu.py prompting for ID
- [X] T033 [US4] Add deletion confirmation prompt (y/n) to delete_task() showing task details before deletion
- [X] T034 [US4] Add cancellation handling to delete_task() returning to menu without deleting
- [X] T035 [US4] Add menu option 5 handler to main.py menu loop calling delete_task()

**Checkpoint**: All user stories should now be independently functional. Feature complete for Basic Level.

**Manual Testing** (from spec.md acceptance scenarios):
- Delete task from list with multiple tasks → verify only that task removed
- Try deleting non-existent task → verify error message
- Delete all tasks then view → verify empty state message

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Add error handling for invalid menu choices in get_menu_choice() returning to menu display
- [X] T037 [P] Add error handling for invalid task ID format (non-integer) in all CLI functions
- [X] T038 [P] Add description length validation (500 char max) to validate_description() in TaskService
- [X] T039 [P] Add description truncation (60 chars + "...") to Task.__str__() for display
- [X] T040 [P] Add whitespace trimming to all description inputs before validation
- [X] T041 [P] Add section separators and formatting to CLI display functions for visual clarity
- [X] T042 [P] Verify all error messages match contracts/cli-operations.md specifications
- [X] T043 [P] Add task count summary to view_all_tasks() showing "Total: X tasks (Y complete, Z incomplete)"
- [X] T044 Update README.md with project overview, setup instructions, and usage examples
- [X] T045 Run complete acceptance testing cycle following tests/acceptance/ scenarios from spec.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Integrates with US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Integrates with US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Integrates with US1 but independently testable

### Within Each User Story

- **US1**: TaskService methods (T013-T014) before CLI functions (T015-T018) before main.py (T019-T020)
- **US2**: TaskService.find_task_by_id (T022) before toggle_task_complete (T021, T023)
- **US3**: TaskService.update_task_description (T026) before CLI implementation (T027-T029)
- **US4**: TaskService.delete_task (T031) before CLI implementation (T032-T034)

### Parallel Opportunities

- **Setup Phase**: All tasks marked [P] can run in parallel (T002, T003, T004, T005)
- **Foundational Phase**: All Task model methods (T006-T010) can be implemented in parallel, but must complete before TaskService (T011-T012)
- **User Stories**: Once Foundational completes, US1, US2, US3, US4 can be worked in parallel by different developers
- **Polish Phase**: All tasks marked [P] (T036-T043) can run in parallel

---

## Parallel Example: User Story 1

**After Foundational phase completes, these can be developed in parallel**:

```bash
# Developer A: Service layer
Task T013: "Implement TaskService.add_task()"
Task T014: "Implement TaskService.get_all_tasks()"

# Developer B: CLI layer (after service layer done)
Task T015: "Create CLI menu module"
Task T016: "Implement get_menu_choice()"
Task T017: "Implement view_all_tasks()"
Task T018: "Implement add_new_task()"

# Developer C: Main application
Task T019: "Create main.py entry point"
Task T020: "Implement exit functionality"
```

**Sequential Integration**: T013-T014 → T015-T018 → T019-T020

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T012) - CRITICAL
3. Complete Phase 3: User Story 1 (T013-T020)
4. **STOP and VALIDATE**: Test US1 independently against spec.md scenarios
5. Deploy/demo MVP if ready

**This gives you a working todo app** with add and view functionality.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (T013-T020) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (T021-T025) → Test independently → Deploy/Demo (now with completion tracking)
4. Add User Story 3 (T026-T030) → Test independently → Deploy/Demo (now with editing)
5. Add User Story 4 (T031-T035) → Test independently → Deploy/Demo (now with deletion)
6. Add Polish (T036-T045) → Final testing → Production release

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T012)
2. **Once Foundational is done**:
   - Developer A: User Story 1 (T013-T020)
   - Developer B: User Story 2 (T021-T025)
   - Developer C: User Story 3 (T026-T030)
   - Developer D: User Story 4 (T031-T035)
3. Stories complete and integrate independently
4. Team completes Polish together (T036-T045)

---

## Notes

- **[P] tasks**: Different files, no dependencies - safe to parallelize
- **[Story] label**: Maps task to specific user story for traceability
- **Each user story**: Independently completable and testable
- **No test tasks**: Manual testing approach per Phase I requirements
- **Commit frequently**: After each task or logical group
- **Stop at checkpoints**: Validate story independently before proceeding
- **Avoid**: Vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Testing Approach

**Manual Testing**: This feature uses manual testing against acceptance scenarios.

**Test Documentation Location**:
- Acceptance scenarios: `spec.md` (User Scenarios & Testing section)
- Detailed test cases: `contracts/cli-operations.md` (Operation-specific test checklist)
- Test records: `tests/notes.md` (manual execution log)

**When to Test**:
1. After completing each user story phase
2. After completing Polish phase
3. Before final delivery

**What to Test** (per spec.md Success Criteria):
- SC-001: Operations complete within 3 seconds
- SC-004: 100% success rate for valid inputs
- SC-005: Clear error messages for invalid inputs
- SC-006: Handle 100 tasks without degradation
- SC-007: 50 rapid consecutive operations without errors
- SC-008: New users understand operations in <5 minutes (use quickstart.md)

---

## Task Summary

**Total Tasks**: 45
- Setup: 5 tasks
- Foundational: 7 tasks (BLOCKING)
- User Story 1 (P1 - MVP): 8 tasks
- User Story 2 (P2): 5 tasks
- User Story 3 (P3): 5 tasks
- User Story 4 (P4): 5 tasks
- Polish: 10 tasks

**Parallel Opportunities**: 16 tasks can run in parallel (marked with [P])

**Estimated Effort**:
- MVP (Setup + Foundational + US1): 20 tasks
- Full Feature: 45 tasks
- Code Estimate: <500 lines total (from plan.md)

**Independent Test Checkpoints**: 4 (one per user story)

**Suggested First Milestone**: Complete through Phase 3 (T001-T020) for working MVP
