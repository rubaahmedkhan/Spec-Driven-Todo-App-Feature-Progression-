# Research: Basic Level - Core Essentials

**Feature**: 001-basic-core-essentials
**Date**: 2025-12-05
**Status**: Complete

## Overview

This document captures technical research and decision-making for the Basic Level Core Essentials feature implementation. Since this is Phase I of a well-defined todo application with clear constitutional requirements, most technical decisions were predetermined.

## Research Areas

### 1. Language & Runtime Environment

**Decision**: Python 3.13+ with standard library

**Rationale**:
- Mandated by constitution (Technology Stack section)
- Python 3.13 provides modern language features while maintaining simplicity
- Standard library includes everything needed for Phase I (datetime for timestamps, no external dependencies)
- Cross-platform compatibility (Windows, macOS, Linux) without additional configuration

**Alternatives Considered**:
- Python 3.11/3.12: Rejected because constitution specifies 3.13+
- External libraries (Click for CLI, dataclasses-json): Rejected to minimize dependencies per constitutional principle

### 2. Data Storage Approach

**Decision**: In-memory storage using Python list

**Rationale**:
- Explicitly required by constitution and README.md Phase I requirements
- Simplest possible implementation for MVP
- No persistence needed between sessions
- Enables focus on architecture and design patterns rather than database complexity
- Python list provides ordered collection with O(1) append and O(n) search (acceptable for <100 tasks)

**Alternatives Considered**:
- Dictionary with ID keys: Rejected - list is simpler and order preservation is a requirement
- SQLite: Rejected - violates Phase I "in-memory only" constraint
- JSON file: Rejected - Phase I explicitly excludes persistence

**Data Structure Design**:
```python
# Service layer maintains:
tasks = []  # List of Task instances
next_id = 1  # Auto-incrementing ID counter
```

### 3. Architecture Pattern

**Decision**: Three-layer architecture (Models, Services, CLI)

**Rationale**:
- Mandated by constitution Principle II (Clean Architecture & Separation of Concerns)
- Enables independent testing of business logic
- Prepares for future evolution (Phase II: add database layer; Phase III: add API layer)
- Simple enough for Phase I MVP while establishing good practices

**Layer Responsibilities**:
- **Models** (`src/models/task.py`): Task entity with data attributes only
- **Services** (`src/services/task_service.py`): Business logic (CRUD operations, validation)
- **CLI** (`src/cli/menu.py`): User interaction, command parsing, display formatting

**Alternatives Considered**:
- Single-file script: Rejected - violates constitutional clean architecture requirement
- Repository pattern: Rejected - unnecessary complexity for in-memory storage
- MVC pattern: Rejected - no "Controller" needed for CLI; three-layer is simpler

### 4. CLI Interaction Model

**Decision**: Menu-driven interface with numbered options

**Rationale**:
- Most intuitive for first-time users (Success Criteria SC-008: understand operations in <5 minutes)
- Clear visual presentation of available operations
- Easy to implement and test
- Standard pattern for CLI applications

**Menu Structure**:
```
Todo App - Main Menu
1. View all tasks
2. Add new task
3. Mark task complete/incomplete
4. Update task description
5. Delete task
6. Exit

Enter choice:
```

**Alternatives Considered**:
- Command-line arguments (`todo add "Buy milk"`): Rejected - harder for new users to discover features
- Interactive REPL with commands: Rejected - unnecessary complexity for Phase I
- Natural language input: Rejected - scope creep, belongs in Phase V (AI features)

### 5. Task Identification

**Decision**: Auto-incrementing integer IDs starting from 1

**Rationale**:
- Specified in spec.md assumptions (Assumption #5)
- Simple for users to remember and type
- Unique within session (no UUID complexity needed)
- Monotonically increasing = predictable behavior

**Implementation**:
- Service maintains `next_id` counter
- IDs persist even after task deletion (no reuse)
- Display format: `[1]`, `[2]`, etc.

**Alternatives Considered**:
- UUID: Rejected - overkill for single-user, single-session
- Reusable IDs: Rejected - confusing if user references deleted task shortly after
- Zero-based indexing: Rejected - users expect counting from 1

### 6. Validation Strategy

**Decision**: Input validation at service layer with user-friendly error messages

**Rationale**:
- Service layer enforces business rules (FR-008: non-empty descriptions)
- CLI layer handles user communication and error display
- Clear separation enables future API addition without duplicating validation

**Validation Rules**:
- Task description: must be non-empty, max 500 characters
- Task ID: must exist in current task list
- All operations provide clear success/error feedback (FR-009)

**Alternatives Considered**:
- CLI-layer validation only: Rejected - business logic should not live in UI
- Exception-based error handling: Considered but simple return values are sufficient for Phase I

### 7. Completion Status Representation

**Decision**: Boolean flag (`is_complete`) with visual indicators in display

**Rationale**:
- Simplest possible implementation
- Clear boolean logic for toggle operation
- Visual indicators: `[✓]` for complete, `[ ]` for incomplete

**Display Format**:
```
[1] [✓] Buy groceries
[2] [ ] Write report
```

**Alternatives Considered**:
- Status enum (TODO, IN_PROGRESS, DONE): Rejected - scope creep, belongs in Intermediate features
- Timestamp of completion: Rejected - not required by spec, adds unnecessary complexity

### 8. Environment & Dependency Management

**Decision**: UV for Python environment and dependency management

**Rationale**:
- Mandated by constitution and README.md
- Modern, fast alternative to pip/venv
- Consistent with project technology stack requirements

**Setup**:
```bash
uv init
uv venv
uv pip install --editable .
```

**Alternatives Considered**:
- pip + venv: Rejected - constitution mandates UV
- Poetry: Rejected - constitution mandates UV
- No environment management: Rejected - unprofessional, doesn't isolate dependencies

## Decisions Summary Table

| Area | Decision | Why | Constitutional Alignment |
|------|----------|-----|--------------------------|
| Language | Python 3.13+ | Mandated | Technology Stack |
| Dependencies | Standard library only | Minimize complexity | Technology Principles |
| Storage | In-memory list | Phase I requirement | Technology Stack |
| Architecture | Three-layer (M-S-C) | Clean separation | Principle II |
| CLI Model | Menu-driven | User-friendly | Success Criteria SC-008 |
| Task IDs | Auto-increment integers | Simple, predictable | Spec Assumption #5 |
| Validation | Service layer | Business logic separation | Principle II |
| Status | Boolean with visual indicator | Simplest viable | Progressive Complexity |
| Env Mgmt | UV | Mandated | Technology Stack |

## Open Questions

**None** - All technical decisions are clear from constitutional requirements and feature specification.

## Next Steps

Proceed to Phase 1:
1. Create data-model.md (Task entity specification)
2. Create contracts/ (CLI command contracts)
3. Create quickstart.md (setup and usage guide)
4. Update agent context with Python/UV information
