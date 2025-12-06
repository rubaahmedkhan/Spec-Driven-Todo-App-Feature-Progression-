---

description: "Task list for Intermediate Level - Organization & Usability implementation"
---

# Tasks: Intermediate Level - Organization & Usability

**Input**: Design documents from `/specs/002-intermediate-organization/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/cli-operations.md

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

**Purpose**: Project initialization and Priority enum creation (prerequisite for all user stories)

- [X] T001 Create src/models/priority.py with Priority enum (HIGH, MEDIUM, LOW)
- [X] T002 [P] Update tests/notes.md with Intermediate Level acceptance scenarios from spec.md
- [X] T003 [P] Verify existing project structure supports Intermediate Level (src/models/, src/services/, src/cli/ all exist)

**Checkpoint**: Priority enum ready - can begin foundational implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Enhance Task class in src/models/task.py with priority and category attributes (with defaults)
- [ ] T005 Add Task.update_priority(new_priority) method to src/models/task.py
- [ ] T006 Add Task.update_category(new_category) method to src/models/task.py
- [ ] T007 Update Task.__str__() method in src/models/task.py to display priority and category indicators
- [ ] T008 Create validate_priority(priority_input) function in src/services/task_service.py
- [ ] T009 Create validate_category(category_input) function in src/services/task_service.py
- [ ] T010 Update add_task() function signature in src/services/task_service.py to accept optional priority and category parameters
- [ ] T011 Add module-level _current_sort_order variable to src/services/task_service.py (for session persistence)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Priorities (Priority: P1) 🎯 MVP

**Goal**: Users can assign and update priority levels (High/Medium/Low) for task organization

**Independent Test**: Create tasks with different priorities (H/M/L), view list to verify priority indicators display correctly, update task priority and verify change reflects. Delivers practical task organization.

### Implementation for User Story 1

- [ ] T012 [US1] Update add_new_task() function in src/cli/menu.py to prompt for priority (with default)
- [ ] T013 [US1] Add priority validation loop to add_new_task() in src/cli/menu.py using task_service.validate_priority()
- [ ] T014 [US1] Pass priority parameter to task_service.add_task() in add_new_task() function
- [ ] T015 [US1] Verify view_all_tasks() function in src/cli/menu.py displays priority indicators (using updated Task.__str__())
- [ ] T016 [US1] Create update_task_priority() function in src/cli/menu.py (prompt for ID and new priority)
- [ ] T017 [US1] Add error handling for invalid task ID in update_task_priority()
- [ ] T018 [US1] Add error handling for invalid priority input in update_task_priority()
- [ ] T019 [US1] Implement task_service.update_task_priority(task_id, new_priority) in src/services/task_service.py
- [ ] T020 [US1] Add menu option 6 "Update task priority" to main menu in src/cli/menu.py (display_menu function)
- [ ] T021 [US1] Add menu handler for option 6 in main() function in main.py (calls update_task_priority)
- [ ] T022 [US1] Update main menu option count validation in get_menu_choice() to accept 1-10 (was 1-6)
- [ ] T023 [US1] Move "Exit" option from 6 to 10 in display_menu() and main() handler

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can now assign and manage task priorities.

**Manual Testing** (from spec.md acceptance scenarios):
- Add task with priority "H" → verify task displays [H] indicator
- Add task without priority → verify default Medium ([M]) assigned
- Update task priority from M to H → verify indicator changes to [H]
- View tasks with mixed priorities → verify all indicators display correctly

---

## Phase 4: User Story 2 - Task Categories (Priority: P2)

**Goal**: Users can organize tasks into categories (Work, Personal, Home, etc.) and view category labels

**Independent Test**: Create tasks with different categories, view list to verify category display, update task category and verify change. Categories work independently from priorities.

### Implementation for User Story 2

- [ ] T024 [US2] Update add_new_task() function in src/cli/menu.py to prompt for category (with default)
- [ ] T025 [US2] Add category validation loop to add_new_task() in src/cli/menu.py using task_service.validate_category()
- [ ] T026 [US2] Pass category parameter to task_service.add_task() in add_new_task() function
- [ ] T027 [US2] Verify view_all_tasks() function displays category labels (using updated Task.__str__())
- [ ] T028 [US2] Create update_task_category() function in src/cli/menu.py (prompt for ID and new category)
- [ ] T029 [US2] Add error handling for invalid task ID in update_task_category()
- [ ] T030 [US2] Add error handling for invalid category input in update_task_category()
- [ ] T031 [US2] Implement task_service.update_task_category(task_id, new_category) in src/services/task_service.py
- [ ] T032 [US2] Add menu option 7 "Update task category" to main menu in src/cli/menu.py
- [ ] T033 [US2] Add menu handler for option 7 in main() function in main.py (calls update_task_category)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can now organize tasks by priority and category.

**Manual Testing** (from spec.md acceptance scenarios):
- Add task with category "Work" → verify category displays
- Add task without category → verify default "General" assigned
- Update task category from "Personal" to "Work" → verify category changes
- View tasks with multiple categories → verify all categories display

---

## Phase 5: User Story 3 - Search and Filter (Priority: P3)

**Goal**: Users can search by keyword and filter by status/priority/category to find specific tasks

**Independent Test**: Create diverse set of tasks (mixed priorities, categories, statuses), apply various filters (keyword, status, priority, category), verify only matching tasks display. Works with tasks that have priorities and categories from US1/US2.

### Implementation for User Story 3

- [ ] T034 [US3] Create filter_tasks() function in src/services/task_service.py with parameters (status, priority, category, keyword)
- [ ] T035 [US3] Implement status filter logic in filter_tasks() (complete, incomplete, all)
- [ ] T036 [US3] Implement priority filter logic in filter_tasks() (High, Medium, Low, all)
- [ ] T037 [US3] Implement category filter logic in filter_tasks() (specific category, all)
- [ ] T038 [US3] Implement keyword search logic in filter_tasks() (case-insensitive substring match)
- [ ] T039 [US3] Test filter combination logic (AND logic - task must match all active filters)
- [ ] T040 [US3] Create search_and_filter_menu() function in src/cli/menu.py (displays filter submenu)
- [ ] T041 [US3] Implement set_keyword_filter() function in src/cli/menu.py (prompts for keyword)
- [ ] T042 [US3] Implement set_status_filter() function in src/cli/menu.py (menu with 3 options)
- [ ] T043 [US3] Implement set_priority_filter() function in src/cli/menu.py (menu with 4 options)
- [ ] T044 [US3] Implement set_category_filter() function in src/cli/menu.py (prompts for category)
- [ ] T045 [US3] Create apply_filters_and_display() function in src/cli/menu.py (calls filter_tasks and displays results)
- [ ] T046 [US3] Add "No results" message handling in apply_filters_and_display() when filter returns empty list
- [ ] T047 [US3] Implement clear_all_filters() function in src/cli/menu.py (resets all filter state)
- [ ] T048 [US3] Add module-level filter state variables to src/cli/menu.py (_keyword, _status_filter, _priority_filter, _category_filter)
- [ ] T049 [US3] Add menu option 8 "Search and filter tasks" to main menu in src/cli/menu.py
- [ ] T050 [US3] Add menu handler for option 8 in main() function in main.py (calls search_and_filter_menu)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can now find tasks efficiently using multiple filter criteria.

**Manual Testing** (from spec.md acceptance scenarios):
- Search keyword "meeting" → verify only matching tasks display
- Filter by status "incomplete" → verify only incomplete tasks display
- Filter by priority "High" → verify only High priority tasks display
- Filter by category "Work" → verify only Work category tasks display
- Combine filters (High + Work + incomplete) → verify only tasks matching all criteria display
- Search with no results → verify "No tasks match" message displays

---

## Phase 6: User Story 4 - Sort Tasks (Priority: P4)

**Goal**: Users can sort tasks by different criteria (priority, category, date, description) for flexible viewing

**Independent Test**: Create tasks with varied attributes, apply different sort orders (priority, category, date, alphabetical), verify tasks appear in expected sequence. Sort works on both full list and filtered results from US3.

### Implementation for User Story 4

- [ ] T051 [US4] Create get_sorted_tasks() function in src/services/task_service.py (applies _current_sort_order)
- [ ] T052 [US4] Implement sort by priority (High→Low and Low→High) in get_sorted_tasks()
- [ ] T053 [US4] Implement sort by category (A-Z and Z-A) in get_sorted_tasks()
- [ ] T054 [US4] Implement sort by creation date (newest first and oldest first) in get_sorted_tasks()
- [ ] T055 [US4] Implement sort by description (A-Z and Z-A) in get_sorted_tasks()
- [ ] T056 [US4] Update get_all_tasks() in src/services/task_service.py to use get_sorted_tasks() if sort active
- [ ] T057 [US4] Update filter_tasks() in src/services/task_service.py to apply sort to filtered results
- [ ] T058 [US4] Create sort_tasks_menu() function in src/cli/menu.py (displays sort submenu with 10 options)
- [ ] T059 [US4] Implement set_sort_order() function in src/cli/menu.py (sets _current_sort_order based on user choice)
- [ ] T060 [US4] Add sort option handlers for all 8 sort criteria (priority↑↓, category↑↓, date↑↓, description↑↓)
- [ ] T061 [US4] Implement clear_sort() function in src/cli/menu.py (resets _current_sort_order to None)
- [ ] T062 [US4] Add current sort display to sort_tasks_menu() showing active sort order
- [ ] T063 [US4] Add menu option 9 "Sort tasks" to main menu in src/cli/menu.py
- [ ] T064 [US4] Add menu handler for option 9 in main() function in main.py (calls sort_tasks_menu)

**Checkpoint**: All user stories should now be independently functional. Feature complete for Intermediate Level.

**Manual Testing** (from spec.md acceptance scenarios):
- Sort by priority (High→Low) → verify High tasks first, then Medium, then Low
- Sort by category (A-Z) → verify tasks grouped alphabetically by category
- Sort by creation date (newest first) → verify most recent tasks appear first
- Sort by description (A-Z) → verify tasks ordered alphabetically
- Apply filter then sort → verify sort applies to filtered results only

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final cleanup

- [ ] T065 [P] Verify all error messages match contracts/cli-operations.md specifications
- [ ] T066 [P] Add filter state display to search_and_filter_menu() showing active filters
- [ ] T067 [P] Test backward compatibility: verify Basic Level operations work with new attributes (add task without priority/category)
- [ ] T068 [P] Verify Task.__str__() truncation: category max 8 chars, description max 45 chars
- [ ] T069 [P] Test empty state messages for filtered results with no matches
- [ ] T070 [P] Verify sort persistence: sort order maintained across multiple view operations
- [ ] T071 [P] Test priority validation: accepts H/M/L and High/Medium/Low (case-insensitive)
- [ ] T072 [P] Test category validation: rejects empty, rejects >20 chars, accepts valid
- [ ] T073 [P] Verify default values: priority=MEDIUM, category="General" when not specified
- [ ] T074 [P] Test filter combination with 3-4 criteria active simultaneously
- [ ] T075 Update README.md with Intermediate Level feature description and usage examples
- [ ] T076 Run complete acceptance testing cycle following tests/acceptance/ scenarios from spec.md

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent from US1 but builds on same foundation
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses priorities/categories from US1/US2 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Works with full lists or filtered results from US3

### Within Each User Story

- **US1 (Priorities)**: Model changes (T004-T007) → Service changes (T008-T011, T019) → CLI prompts (T012-T018) → Menu integration (T020-T023)
- **US2 (Categories)**: Uses foundation from US1 → Service updates (T031) → CLI prompts (T024-T030) → Menu integration (T032-T033)
- **US3 (Search/Filter)**: Service filter function (T034-T039) → CLI filter menu (T040-T050)
- **US4 (Sort)**: Service sort function (T051-T057) → CLI sort menu (T058-T064)

### Parallel Opportunities

- **Setup Phase**: T002 and T003 can run in parallel (different files)
- **Foundational Phase**: Tasks are sequential (each builds on previous)
- **User Stories**: After Foundational completes, US1, US2, US3, US4 can be worked in parallel by different developers
- **Polish Phase**: All tasks marked [P] (T065-T074) can run in parallel

---

## Parallel Example: User Story 1

**After Foundational phase completes, these can be developed in sequence**:

```bash
# Step 1: CLI layer (uses existing foundation)
Tasks T012-T018: Update add_new_task() and create update_task_priority() in menu.py

# Step 2: Service layer extension
Task T019: Implement update_task_priority() in task_service.py

# Step 3: Menu integration
Tasks T020-T023: Add menu option 6 and update menu handlers
```

**Sequential within US1**: T012-T018 → T019 → T020-T023

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T011) - CRITICAL
3. Complete Phase 3: User Story 1 (T012-T023)
4. **STOP and VALIDATE**: Test US1 independently against spec.md scenarios
5. Deploy/demo MVP if ready

**This gives you task priority management** - users can organize tasks by urgency (High/Medium/Low).

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (T012-T023) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (T024-T033) → Test independently → Deploy/Demo (now with categories)
4. Add User Story 3 (T034-T050) → Test independently → Deploy/Demo (now with search/filter)
5. Add User Story 4 (T051-T064) → Test independently → Deploy/Demo (now with sorting)
6. Add Polish (T065-T076) → Final testing → Production release

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T011)
2. **Once Foundational is done**:
   - Developer A: User Story 1 (T012-T023)
   - Developer B: User Story 2 (T024-T033)
   - Developer C: User Story 3 (T034-T050)
   - Developer D: User Story 4 (T051-T064)
3. Stories complete and integrate independently
4. Team completes Polish together (T065-T076)

---

## Notes

- **[P] tasks**: Different files or independent validation - safe to parallelize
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
- SC-001: Priority assignment within 3 seconds
- SC-002: Priority/category updates immediate, no errors
- SC-003: Search results within 1 second for 1000 tasks
- SC-004: Filter operations within 1 second
- SC-005: Combine 3 filter criteria successfully
- SC-006: Sort operations within 1 second
- SC-007: Search 100% accurate (no false positives/negatives)
- SC-008: 95% users filter by category within 2 minutes
- SC-009: Handle 500 tasks without degradation
- SC-010: All Basic Level operations work with new attributes
- SC-011: Complete realistic workflow within 5 minutes
- SC-012: Error messages guide users 100% of time

---

## Task Summary

**Total Tasks**: 76
- Setup: 3 tasks
- Foundational: 8 tasks (BLOCKING)
- User Story 1 (P1 - MVP): 12 tasks
- User Story 2 (P2): 10 tasks
- User Story 3 (P3): 17 tasks
- User Story 4 (P4): 14 tasks
- Polish: 12 tasks

**Parallel Opportunities**: 14 tasks can run in parallel (marked with [P])

**Estimated Effort**:
- MVP (Setup + Foundational + US1): 23 tasks
- Full Feature: 76 tasks
- Code Estimate: +300-400 LOC (from plan.md)

**Independent Test Checkpoints**: 4 (one per user story)

**Suggested First Milestone**: Complete through Phase 3 (T001-T023) for working MVP with priority management
