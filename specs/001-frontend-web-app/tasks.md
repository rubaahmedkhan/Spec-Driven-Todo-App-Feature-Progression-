# Tasks: Frontend Web Application for Todo Management

**Input**: Design documents from `/specs/001-frontend-web-app/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/api-endpoints.yml

**Tests**: Tests are OPTIONAL and not included in this implementation plan. Focus is on manual acceptance testing per quickstart.md.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1-US6)
- Include exact file paths in descriptions

## Path Conventions

- **Frontend root**: `frontend/` at repository root
- All paths relative to `frontend/` directory
- Example: `frontend/lib/types.ts`, `frontend/components/auth/LoginForm.tsx`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create Next.js 16+ project with TypeScript in frontend/ directory
- [ ] T002 Install dependencies: next@16+, react, react-dom, typescript, tailwind CSS, better-auth
- [ ] T003 [P] Configure TypeScript in frontend/tsconfig.json
- [ ] T004 [P] Configure Tailwind CSS in frontend/tailwind.config.js
- [ ] T005 [P] Configure Next.js in frontend/next.config.js
- [ ] T006 [P] Create .env.example with BETTER_AUTH_SECRET and NEXT_PUBLIC_API_BASE_URL
- [ ] T007 [P] Create .gitignore with node_modules, .env.local, .next
- [ ] T008 Create directory structure: app/, components/, lib/, hooks/, public/
- [ ] T009 [P] Setup ESLint and Prettier configuration files

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T010 [P] Create TypeScript types in frontend/lib/types.ts (User, AuthSession, Task, CreateTaskInput, UpdateTaskInput, ApiError, ApiResponse)
- [ ] T011 [P] Create validation utilities in frontend/lib/utils.ts (validators.email, validators.password, validators.required, validateForm)
- [ ] T012 Create API client in frontend/lib/api.ts (ApiClient class with getTasks, createTask, updateTask, deleteTask, toggleTaskComplete methods)
- [ ] T013 Configure Better Auth in frontend/lib/auth.ts (JWT plugin, session storage, httpOnly cookies)
- [ ] T014 Create middleware for route protection in frontend/middleware.ts (redirect /dashboard/* to /auth/login if unauthenticated)
- [ ] T015 [P] Create generic UI components: frontend/components/ui/Button.tsx
- [ ] T016 [P] Create generic UI components: frontend/components/ui/Input.tsx
- [ ] T017 [P] Create generic UI components: frontend/components/ui/Loading.tsx
- [ ] T018 [P] Create generic UI components: frontend/components/ui/ErrorMessage.tsx
- [ ] T019 Create root layout in frontend/app/layout.tsx (Better Auth provider, Tailwind CSS imports)
- [ ] T020 Create landing page in frontend/app/page.tsx (redirect logic to /auth/login or /dashboard based on session)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration and Login (Priority: P1) 🎯 MVP

**Goal**: Enable users to create accounts, log in, log out, and persist sessions across page refreshes

**Independent Test**: Create account → logout → login → refresh page → verify session persists → logout → verify redirect

### Implementation for User Story 1

- [ ] T021 [P] [US1] Create auth layout in frontend/app/auth/layout.tsx (centered form container, responsive design)
- [ ] T022 [P] [US1] Create signup page in frontend/app/auth/signup/page.tsx (render SignupForm, redirect if already logged in)
- [ ] T023 [P] [US1] Create login page in frontend/app/auth/login/page.tsx (render LoginForm, redirect if already logged in)
- [ ] T024 [P] [US1] Create SignupForm component in frontend/components/auth/SignupForm.tsx (email/password inputs, validation, Better Auth signUp)
- [ ] T025 [P] [US1] Create LoginForm component in frontend/components/auth/LoginForm.tsx (email/password inputs, validation, Better Auth signIn)
- [ ] T026 [P] [US1] Create LogoutButton component in frontend/components/auth/LogoutButton.tsx (Better Auth signOut, redirect to /auth/login)
- [ ] T027 [US1] Add client-side form validation to SignupForm (email format, password min 8 chars, display error messages)
- [ ] T028 [US1] Add client-side form validation to LoginForm (required fields, display error messages)
- [ ] T029 [US1] Implement error handling for signup failures (invalid email, existing user, network errors)
- [ ] T030 [US1] Implement error handling for login failures (invalid credentials, network errors)
- [ ] T031 [US1] Add loading states to SignupForm and LoginForm (disable submit button, show spinner during API call)
- [ ] T032 [US1] Test session persistence by refreshing page after login (verify user remains logged in)
- [ ] T033 [US1] Test logout functionality (verify session cleared, redirect to login, cannot access dashboard)

**Checkpoint**: User Story 1 complete - users can signup, login, logout, and sessions persist. This is a working MVP!

---

## Phase 4: User Story 2 - View and Browse Tasks (Priority: P2)

**Goal**: Display all tasks belonging to authenticated user in a clean, organized list

**Independent Test**: Login → verify empty state → add tasks via backend → refresh → see task list with title, description, completion status

### Implementation for User Story 2

- [ ] T034 [US2] Create dashboard layout in frontend/app/dashboard/layout.tsx (Header with logout button, main content area)
- [ ] T035 [US2] Create dashboard page in frontend/app/dashboard/page.tsx (fetch tasks, render TaskList)
- [ ] T036 [P] [US2] Create Header component in frontend/components/layout/Header.tsx (app title, logout button, responsive nav)
- [ ] T037 [P] [US2] Create TaskList component in frontend/components/tasks/TaskList.tsx (map tasks to TaskItem, handle empty state)
- [ ] T038 [P] [US2] Create TaskItem component in frontend/components/tasks/TaskItem.tsx (display title, description, completed status, action buttons)
- [ ] T039 [P] [US2] Create EmptyState component in frontend/components/tasks/EmptyState.tsx (message prompting user to create first task)
- [ ] T040 [US2] Implement task fetching in dashboard page using api.getTasks(userId)
- [ ] T041 [US2] Add loading state while fetching tasks (show Loading spinner)
- [ ] T042 [US2] Add error handling for failed task fetch (display ErrorMessage, suggest retry)
- [ ] T043 [US2] Implement visual distinction for completed tasks in TaskItem (strikethrough title, muted colors)
- [ ] T044 [US2] Add responsive design to TaskList (grid on desktop, stack on mobile, adjust spacing)
- [ ] T045 [US2] Test empty state display when user has no tasks
- [ ] T046 [US2] Test task list display with multiple tasks (verify all details shown: title, description, completion)

**Checkpoint**: User Story 2 complete - users can view their task list in a clean, responsive interface

---

## Phase 5: User Story 3 - Create New Tasks (Priority: P2)

**Goal**: Enable users to add new tasks with title (required) and optional description

**Independent Test**: Login → click "Add Task" → enter title/description → submit → verify task appears in list

### Implementation for User Story 3

- [ ] T047 [P] [US3] Create TaskForm component in frontend/components/tasks/TaskForm.tsx (title/description inputs, submit/cancel buttons, validation)
- [ ] T048 [US3] Add "Add Task" button to dashboard page (opens TaskForm modal or inline form)
- [ ] T049 [US3] Implement task creation in TaskForm using api.createTask(userId, input)
- [ ] T050 [US3] Add client-side validation to TaskForm (title required, max lengths, display errors)
- [ ] T051 [US3] Add loading state to TaskForm submit button (disable during API call, show spinner)
- [ ] T052 [US3] Add error handling for failed task creation (network errors, validation errors from backend)
- [ ] T053 [US3] Update task list after successful creation (add new task to state, close form)
- [ ] T054 [US3] Add success message after task creation (toast notification or inline message)
- [ ] T055 [US3] Test creating task with title only (description empty)
- [ ] T056 [US3] Test creating task with title and description
- [ ] T057 [US3] Test validation error when submitting without title
- [ ] T058 [US3] Test new task appears in list after creation

**Checkpoint**: User Story 3 complete - users can create new tasks with full validation and error handling

---

## Phase 6: User Story 6 - Toggle Task Completion Status (Priority: P2)

**Goal**: Allow users to mark tasks as complete or incomplete to track progress

**Independent Test**: Login → create task → click checkbox to mark complete → verify strikethrough → click again → verify unmarked → refresh → verify status persists

### Implementation for User Story 6

- [ ] T059 [US6] Add completion checkbox/button to TaskItem component (visual indicator for completed/incomplete)
- [ ] T060 [US6] Implement toggle completion handler in TaskItem using api.toggleTaskComplete(userId, taskId)
- [ ] T061 [US6] Add optimistic UI update (toggle visual state immediately, revert on error)
- [ ] T062 [US6] Add loading state during toggle (disable checkbox, show mini spinner)
- [ ] T063 [US6] Add error handling for failed toggle (revert UI state, display error message)
- [ ] T064 [US6] Update task state in parent component after successful toggle
- [ ] T065 [US6] Test marking incomplete task as complete (verify visual change)
- [ ] T066 [US6] Test marking complete task as incomplete (verify visual change)
- [ ] T067 [US6] Test completion status persists after page refresh

**Checkpoint**: User Story 6 complete - users can toggle task completion with immediate feedback

---

## Phase 7: User Story 4 - Update Existing Tasks (Priority: P3)

**Goal**: Enable users to edit task title and description to keep information accurate

**Independent Test**: Login → create task → click edit → modify title/description → save → verify changes → cancel edit → verify no change

### Implementation for User Story 4

- [ ] T068 [US4] Add "Edit" button to TaskItem component (opens edit mode)
- [ ] T069 [US4] Add edit mode state to TaskItem or TaskList (toggle between view/edit modes)
- [ ] T070 [US4] Reuse TaskForm component for editing (pre-fill with current task data, change submit label to "Save")
- [ ] T071 [US4] Implement task update in TaskForm using api.updateTask(userId, taskId, input)
- [ ] T072 [US4] Add client-side validation to edit form (title required, same as create)
- [ ] T073 [US4] Add cancel button to edit form (revert to view mode without saving)
- [ ] T074 [US4] Add loading state during update (disable save button, show spinner)
- [ ] T075 [US4] Add error handling for failed update (network errors, validation errors)
- [ ] T076 [US4] Update task in list after successful save (replace old data with updated data)
- [ ] T077 [US4] Test editing task title only
- [ ] T078 [US4] Test editing task description only
- [ ] T079 [US4] Test editing both title and description
- [ ] T080 [US4] Test cancel button reverts changes
- [ ] T081 [US4] Test validation error when clearing title during edit

**Checkpoint**: User Story 4 complete - users can edit existing tasks with full validation

---

## Phase 8: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Allow users to permanently delete tasks they no longer need

**Independent Test**: Login → create task → click delete → see confirmation → confirm → verify task removed → refresh → verify task still gone

### Implementation for User Story 5

- [ ] T082 [P] [US5] Create DeleteConfirmDialog component in frontend/components/tasks/DeleteConfirmDialog.tsx (modal with confirm/cancel buttons)
- [ ] T083 [US5] Add "Delete" button to TaskItem component (opens DeleteConfirmDialog)
- [ ] T084 [US5] Implement dialog state management (open/close confirmation dialog)
- [ ] T085 [US5] Implement task deletion in dialog using api.deleteTask(userId, taskId)
- [ ] T086 [US5] Add loading state during deletion (disable confirm button, show spinner)
- [ ] T087 [US5] Add error handling for failed deletion (network errors, display error message)
- [ ] T088 [US5] Remove task from list after successful deletion (filter out deleted task from state)
- [ ] T089 [US5] Add success message after deletion (toast notification)
- [ ] T090 [US5] Test delete confirmation dialog appears when clicking delete
- [ ] T091 [US5] Test cancel button in dialog keeps task
- [ ] T092 [US5] Test confirm button removes task from list
- [ ] T093 [US5] Test deleted task does not reappear after page refresh

**Checkpoint**: User Story 5 complete - users can delete tasks with confirmation dialog

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final polish

- [ ] T094 [P] Add app favicon in frontend/public/favicon.ico
- [ ] T095 [P] Create Footer component in frontend/components/layout/Footer.tsx (copyright, links)
- [ ] T096 [P] Add footer to dashboard layout
- [ ] T097 Add proper error boundary for React errors in root layout
- [ ] T098 Implement 401 error handling across all API calls (redirect to login on token expiry)
- [ ] T099 Implement 403 error handling (display permission error message)
- [ ] T100 Implement 404 error handling for missing tasks (display not found message)
- [ ] T101 Implement 500 error handling (display generic server error message with retry)
- [ ] T102 Add responsive meta tags to root layout (viewport, mobile-friendly)
- [ ] T103 Optimize images and static assets for performance
- [ ] T104 Add loading.tsx for dashboard route (Next.js loading UI)
- [ ] T105 Add error.tsx for dashboard route (Next.js error UI)
- [ ] T106 Test responsive design on mobile (320px), tablet (768px), desktop (1024px+)
- [ ] T107 Test all error scenarios (network failure, token expiry, validation errors)
- [ ] T108 Run through quickstart.md manual testing checklist
- [ ] T109 Update README.md with project overview, setup instructions, architecture summary
- [ ] T110 Create .env.example with all required environment variables and comments

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-8)**: All depend on Foundational phase completion
  - US1 (P1): Authentication foundation - should complete first
  - US2 (P2): View tasks - depends on US1 for authentication
  - US3 (P2): Create tasks - depends on US1 for authentication, independent of US2
  - US6 (P2): Toggle completion - depends on US2 for task display
  - US4 (P3): Edit tasks - depends on US2 for task display, can reuse US3 form
  - US5 (P3): Delete tasks - depends on US2 for task display
- **Polish (Phase 9)**: Depends on all desired user stories being complete

### User Story Dependencies

- **US1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **US2 (P2)**: Depends on US1 for authentication context
- **US3 (P2)**: Depends on US1 for authentication context - Independent of US2
- **US6 (P2)**: Depends on US2 for task list display - Independent of US3
- **US4 (P3)**: Depends on US2 for task display, can reuse TaskForm from US3
- **US5 (P3)**: Depends on US2 for task display - Independent of US3, US4, US6

### Within Each User Story

- Components before integration
- UI components can be built in parallel (marked [P])
- Integration tasks depend on component completion
- Error handling after core functionality
- Testing after implementation

### Parallel Opportunities

- **Phase 1 (Setup)**: Tasks T003-T007 can run in parallel
- **Phase 2 (Foundational)**: Tasks T010-T011, T015-T018 can run in parallel
- **US1**: T021-T026 can run in parallel (all component creation)
- **US2**: T036-T039 can run in parallel (all component creation)
- **US3**: T047 can run in parallel with other tasks after foundational
- **US4**: Reuses TaskForm, so less parallelization
- **US5**: T082 can run in parallel with other dialog components
- **Phase 9**: T094-T096 can run in parallel

---

## Parallel Example: User Story 1 (Authentication)

```bash
# Launch all component creation tasks together for US1:
Task T021: "Create auth layout in frontend/app/auth/layout.tsx"
Task T022: "Create signup page in frontend/app/auth/signup/page.tsx"
Task T023: "Create login page in frontend/app/auth/login/page.tsx"
Task T024: "Create SignupForm component in frontend/components/auth/SignupForm.tsx"
Task T025: "Create LoginForm component in frontend/components/auth/LoginForm.tsx"
Task T026: "Create LogoutButton component in frontend/components/auth/LogoutButton.tsx"

# Then complete integration tasks sequentially:
Task T027-T033 (validation, error handling, testing)
```

---

## Parallel Example: User Story 2 (View Tasks)

```bash
# Launch all component creation tasks together for US2:
Task T036: "Create Header component in frontend/components/layout/Header.tsx"
Task T037: "Create TaskList component in frontend/components/tasks/TaskList.tsx"
Task T038: "Create TaskItem component in frontend/components/tasks/TaskItem.tsx"
Task T039: "Create EmptyState component in frontend/components/tasks/EmptyState.tsx"

# Then complete integration tasks sequentially:
Task T034-T035, T040-T046 (layout, fetch, error handling, testing)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T009)
2. Complete Phase 2: Foundational (T010-T020) - CRITICAL
3. Complete Phase 3: User Story 1 (T021-T033)
4. **STOP and VALIDATE**: Test signup, login, logout, session persistence
5. **MVP READY**: Users can authenticate - foundation for all other features

### Incremental Delivery (Recommended)

1. **Milestone 1**: Setup + Foundational → Core infrastructure ready
2. **Milestone 2**: + US1 (Auth) → MVP! Users can signup/login ✅
3. **Milestone 3**: + US2 (View) → Users can see their tasks ✅
4. **Milestone 4**: + US3 (Create) → Users can add tasks ✅
5. **Milestone 5**: + US6 (Toggle) → Users can track completion ✅
6. **Milestone 6**: + US4 (Edit) → Users can modify tasks ✅
7. **Milestone 7**: + US5 (Delete) → Full CRUD complete ✅
8. **Milestone 8**: + Polish → Production-ready ✅

Each milestone delivers working, testable functionality!

### Parallel Team Strategy

With multiple developers:

1. **Week 1**: Team completes Setup + Foundational together
2. **Week 2**: All developers work on US1 together (critical path)
3. **Week 3+**: Once US1 complete:
   - Developer A: US2 (View tasks)
   - Developer B: US3 (Create tasks)
   - Developer C: US6 (Toggle completion)
4. **Week 4**: US4 and US5 can proceed in parallel
5. **Week 5**: Polish and integration testing

---

## Summary

- **Total Tasks**: 110 tasks
- **Setup**: 9 tasks (T001-T009)
- **Foundational**: 11 tasks (T010-T020)
- **User Story 1 (P1)**: 13 tasks (T021-T033) - Authentication
- **User Story 2 (P2)**: 13 tasks (T034-T046) - View tasks
- **User Story 3 (P2)**: 12 tasks (T047-T058) - Create tasks
- **User Story 6 (P2)**: 9 tasks (T059-T067) - Toggle completion
- **User Story 4 (P3)**: 14 tasks (T068-T081) - Edit tasks
- **User Story 5 (P3)**: 12 tasks (T082-T093) - Delete tasks
- **Polish**: 17 tasks (T094-T110) - Cross-cutting concerns

**Parallel Opportunities**: 28 tasks marked [P] can run in parallel within their phase

**MVP Scope**: Phase 1 (Setup) + Phase 2 (Foundational) + Phase 3 (US1) = **33 tasks** for working authentication

**Full Basic CRUD**: All 6 user stories + Polish = **110 tasks** for production-ready application

---

## Notes

- [P] tasks = different files, no dependencies, can run in parallel
- [Story] label (US1-US6) maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- Manual testing per quickstart.md after each story completion
- Commit after each task or logical group
- No automated tests included (manual acceptance testing approach)
- All file paths use `frontend/` prefix for clarity
