# Implementation Plan: Advanced Intelligent Features

**Branch**: `003-advanced-intelligent-features` | **Date**: 2025-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/003-advanced-intelligent-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan implements intelligent task management features including due dates with visual reminders and recurring task automation. The approach extends the existing Task model and service layer with optional datetime fields while maintaining clean architecture separation. Due date status indicators (OVERDUE, DUE TODAY, UPCOMING) are calculated dynamically at display time, and recurring tasks leverage the existing task creation pipeline to auto-generate new instances on completion.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (datetime, timedelta modules)
**Storage**: In-memory list (Phase I constraint - no persistence across sessions)
**Testing**: Manual CLI testing against acceptance scenarios (automated tests out of scope for Phase I)
**Target Platform**: Cross-platform CLI (Windows/macOS/Linux via Python interpreter)
**Project Type**: Single project (CLI application)
**Performance Goals**:
- Due date status calculation: <100ms for task lists up to 1000 items
- Recurring task generation: <1 second on completion
- Startup notification: <2 seconds

**Constraints**:
- No external dependencies beyond Python standard library
- In-memory storage only (constitutional requirement for Phase I)
- Date-only (no time component for due dates)
- Simple recurrence patterns only (daily/weekly/monthly)

**Scale/Scope**:
- Support hundreds of tasks in memory
- Three recurrence patterns (daily, weekly, monthly)
- Three reminder states (overdue, due today, upcoming)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Spec-Driven Development ✅
- **Status**: PASS
- **Evidence**: Complete specification exists at `specs/003-advanced-intelligent-features/spec.md` with 20 functional requirements, 7 success criteria, and comprehensive user scenarios
- **Validation**: Specification created and validated before planning phase

### II. Clean Architecture & Separation of Concerns ✅
- **Status**: PASS
- **Layer Adherence**:
  - `models/task.py`: Will add due_date and recurrence_pattern fields to Task entity
  - `services/task_service.py`: Will add date validation, status calculation, and recurring task generation logic
  - `cli/menu.py`: Will add UI prompts for due dates and recurrence, display indicators
- **Justification**: All new logic stays within appropriate layers. No layer skipping or circular dependencies introduced.

### III. Progressive Complexity ✅
- **Status**: PASS
- **Progression Compliance**:
  - Basic Level (001): ✅ Implemented (Add, Delete, Update, View, Mark Complete)
  - Intermediate Level (002): ✅ Implemented (Priorities, Categories, Search, Filter, Sort)
  - Advanced Level (003): 🔄 Current feature (Due Dates, Recurring Tasks)
- **Build Order**: This feature correctly follows after Basic and Intermediate completion
- **Dependency Check**: Recurring tasks copy priority and category from Intermediate features

### IV. AI-Assisted Development with Human Oversight ✅
- **Status**: PASS
- **Compliance**: This plan will guide Claude Code generation; human review required before acceptance
- **Spec → Generate → Test → Refine**: Planning workflow follows constitutional cycle

### V. Documentation as First-Class Artifact ✅
- **Status**: PASS
- **Required Artifacts**:
  - ✅ Specification (spec.md) - created and validated
  - ✅ Implementation Plan (plan.md) - this document
  - 🔄 Research findings (research.md) - will be generated in Phase 0
  - 🔄 Data model (data-model.md) - will be generated in Phase 1
  - 🔄 Quickstart guide (quickstart.md) - will be generated in Phase 1
  - 🔄 README updates - will be performed during implementation

### Technology Stack Compliance ✅
- **Status**: PASS
- **Stack Adherence**:
  - ✅ Python 3.13+ (matches constitutional requirement)
  - ✅ Python standard library only (datetime, timedelta)
  - ✅ In-memory storage (no database - Phase I constraint)
  - ✅ Claude Code for implementation
  - ✅ Spec-Kit Plus workflow (this planning process)

### Summary: All Gates PASSED ✅

No constitutional violations detected. Feature design aligns with all five core principles and technology stack requirements. Ready to proceed to Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── task.py              # EXTEND: Add due_date, recurrence_pattern fields
│   ├── priority.py          # UNCHANGED: Existing Priority enum
│   └── recurrence.py        # NEW: Recurrence pattern enum (None, Daily, Weekly, Monthly)
├── services/
│   ├── task_service.py      # EXTEND: Add date validation, status calculation, recurring task logic
│   └── date_service.py      # NEW: Due date calculations and status determination
└── cli/
    └── menu.py              # EXTEND: Add due date/recurrence prompts, display indicators

tests/
└── manual/                  # Manual test scenarios (automated tests out of Phase I scope)
    └── advanced-features-test-cases.md
```

**Structure Decision**: Single project structure (Option 1) as this is a CLI application. All new functionality integrates into existing three-layer architecture:
- **Models**: Task entity extended with temporal fields
- **Services**: Business logic for date handling and recurrence
- **CLI**: User interface enhancements for date input and status display

**Files to Modify**:
- `src/models/task.py`: Add optional `due_date: Optional[date]` and `recurrence_pattern: Optional[Recurrence]` attributes
- `src/services/task_service.py`: Extend `add_task()`, `toggle_task_complete()`, add date validation functions
- `src/cli/menu.py`: Add menu options and prompts for due date and recurrence input

**Files to Create**:
- `src/models/recurrence.py`: Enum for recurrence patterns (NONE, DAILY, WEEKLY, MONTHLY)
- `src/services/date_service.py`: Pure functions for date calculations, status determination, notification generation

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No constitutional violations. This section intentionally left minimal.
