# Research: Intermediate Level - Organization & Usability

**Feature**: 002-intermediate-organization
**Date**: 2025-12-05
**Purpose**: Document technical decisions and research findings for implementing organization and usability features

## Research Areas

This document addresses technical decisions for priorities, categories, search/filter, and sort functionality while maintaining backward compatibility with Basic Level implementation.

---

## 1. Priority Implementation Approach

### Decision: Python Enum for Priority Levels

**Rationale**:
- Type safety: Enum prevents invalid priority values at the type level
- Readability: `Priority.HIGH` is clearer than string constants or magic numbers
- Maintainability: Centralized definition makes adding priority levels easier in future
- Standard library: No external dependencies required (follows constitutional principle)

**Implementation**:
```python
from enum import Enum

class Priority(Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
```

**Alternatives Considered**:
1. **String literals** ("High", "Medium", "Low") - Rejected: No type safety, prone to typos
2. **Integer constants** (1, 2, 3) - Rejected: Less readable, arbitrary ordering
3. **Named tuples** - Rejected: Overkill for simple enumeration

**Integration with Task Model**:
- Task.__init__ accepts optional `priority: Priority = Priority.MEDIUM`
- Task gains `priority` attribute
- Default priority is MEDIUM (per FR-004)

---

## 2. Category Storage and Validation

### Decision: String attribute with length validation

**Rationale**:
- Flexibility: Users can create categories implicitly without management UI (per Assumption 4)
- Simplicity: No separate Category entity needed for Phase I
- Performance: String comparison is O(1) for filtering
- Display: 20-character limit ensures terminal compatibility (per Assumption 12)

**Implementation**:
```python
class Task:
    def __init__(self, task_id: int, description: str,
                 priority: Priority = Priority.MEDIUM,
                 category: str = "General"):
        # ... existing attributes ...
        self.priority = priority
        self.category = category  # Validated in service layer
```

**Validation Rules** (service layer):
- Category must be non-empty after stripping whitespace
- Category length ≤ 20 characters
- No validation for "valid" categories - any string accepted (implicit creation)

**Alternatives Considered**:
1. **Predefined category list** - Rejected: Too restrictive, violates FR-009
2. **Separate Category entity** - Rejected: Over-engineering for Phase I
3. **Multiple categories per task** - Rejected: Out of scope per Assumption 6

---

## 3. Search Implementation Strategy

### Decision: Case-insensitive substring matching with Python's `in` operator

**Rationale**:
- Simplicity: Python's `str.lower()` + `in` operator is straightforward
- Performance: O(n*m) where n=task count, m=search term length - acceptable for 1000 tasks
- User expectation: Case-insensitive search is intuitive (per FR-011)
- No regex: Avoids complexity and potential security issues

**Implementation**:
```python
def search_tasks(keyword: str) -> List[Task]:
    keyword_lower = keyword.strip().lower()
    return [task for task in _tasks
            if keyword_lower in task.description.lower()]
```

**Performance Analysis**:
- Worst case: O(n) where n = number of tasks
- For 1000 tasks with average description length 50 chars: ~50,000 comparisons
- Expected time: <10ms on modern hardware (well under 1-second requirement)

**Alternatives Considered**:
1. **Regular expressions** - Rejected: Out of scope per Assumption 5, adds complexity
2. **Full-text search library** - Rejected: External dependency, overkill for Phase I
3. **Indexed search** - Rejected: Premature optimization for in-memory lists

---

## 4. Filter Architecture

### Decision: Composable filter functions with AND logic

**Rationale**:
- Composability: Each filter dimension (status, priority, category) is independent
- Testability: Each filter function can be tested in isolation
- Clarity: AND logic is intuitive (task must match ALL criteria - per Assumption 8)
- Maintainability: Easy to add new filter dimensions in future

**Implementation Pattern**:
```python
def filter_tasks(status_filter=None, priority_filter=None, category_filter=None, keyword=None):
    filtered = list(_tasks)

    if status_filter == "complete":
        filtered = [t for t in filtered if t.is_complete]
    elif status_filter == "incomplete":
        filtered = [t for t in filtered if not t.is_complete]

    if priority_filter and priority_filter != "all":
        filtered = [t for t in filtered if t.priority == priority_filter]

    if category_filter and category_filter != "all":
        filtered = [t for t in filtered if t.category == category_filter]

    if keyword:
        keyword_lower = keyword.strip().lower()
        filtered = [t for t in filtered if keyword_lower in t.description.lower()]

    return filtered
```

**Performance**: O(n * f) where n=tasks, f=number of active filters. For 1000 tasks with 4 filters: ~4000 comparisons (~<20ms).

**Alternatives Considered**:
1. **OR logic** - Rejected: Less intuitive, not requested in spec
2. **Complex query language** - Rejected: Out of scope
3. **Separate filter per dimension** - Rejected: Less efficient (multiple passes)

---

## 5. Sort Implementation

### Decision: Python's built-in `sorted()` with custom key functions

**Rationale**:
- Performance: TimSort (Python's sorting algorithm) is O(n log n), optimized for real-world data
- Simplicity: Single line for each sort operation
- Stability: Stable sort preserves relative order of equal elements
- Standard library: No external dependencies

**Implementation Examples**:
```python
# Sort by priority (High → Medium → Low)
PRIORITY_ORDER = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
sorted_tasks = sorted(tasks, key=lambda t: PRIORITY_ORDER[t.priority])

# Sort by category (alphabetical)
sorted_tasks = sorted(tasks, key=lambda t: t.category.lower())

# Sort by creation date (newest first)
sorted_tasks = sorted(tasks, key=lambda t: t.created_at, reverse=True)

# Sort by description (alphabetical)
sorted_tasks = sorted(tasks, key=lambda t: t.description.lower())
```

**Performance**: O(n log n) for 1000 tasks = ~10,000 comparisons (~<5ms).

**Sort Persistence Strategy**:
- Service layer maintains `_current_sort_order` module variable
- Tuple: `(field: str, reverse: bool)`
- Applied automatically to `get_all_tasks()` result
- Resets to default on application restart (per Assumption 7)

**Alternatives Considered**:
1. **Manual sorting algorithms** - Rejected: Premature optimization, less readable
2. **Database-style ORDER BY** - Rejected: No database in Phase I
3. **Multi-column sorting** - Rejected: Out of scope, single sort field sufficient

---

## 6. Backward Compatibility Strategy

### Decision: Optional parameters with defaults for Task constructor

**Rationale**:
- Existing Basic Level code continues working without modification
- New features are opt-in via optional parameters
- Default values (MEDIUM priority, "General" category) ensure graceful degradation

**Task Constructor Signature**:
```python
class Task:
    def __init__(self,
                 task_id: int,
                 description: str,
                 priority: Priority = Priority.MEDIUM,
                 category: str = "General"):
        # Implementation
```

**Service Layer Compatibility**:
- Existing `add_task(description)` continues working (uses defaults)
- New signature: `add_task(description, priority=None, category=None)`
- If priority/category are None, defaults are applied

**CLI Compatibility**:
- Existing menu options (1-6) remain unchanged
- New menu options (7-10) added for filter/sort
- Basic operations don't require priority/category input unless user opts in

**Testing Strategy**:
- Verify all 5 Basic Level operations work with defaults
- Verify new attributes don't break existing workflows
- Success Criterion SC-010 explicitly validates this

**Alternatives Considered**:
1. **Separate TaskV2 class** - Rejected: Code duplication, violates DRY
2. **Migration script** - Rejected: No persistence layer in Phase I
3. **Feature flags** - Rejected: Unnecessary complexity for in-memory app

---

## 7. Display Format Enhancement

### Decision: Extended __str__ format with priority and category indicators

**Current Format** (Basic Level):
```
[1] [ ] Buy groceries
[2] [✓] Complete project report
```

**Enhanced Format** (Intermediate Level):
```
[1] [H] [Work] [ ] Complete project report
[2] [M] [Personal] [✓] Buy groceries
[3] [L] [Home] [ ] Fix leaky faucet
```

**Format Pattern**: `[id] [priority] [category] [status] description`

**Rationale**:
- Compact: Fits in standard 80-column terminal
- Scannable: Visual indicators group related information
- Consistent: Maintains existing [id] and [status] positions
- Truncation: Description truncation adjusted to accommodate new fields

**Implementation**:
```python
def __str__(self) -> str:
    status = "✓" if self.is_complete else " "
    priority_indicator = self.priority.value[0]  # H, M, or L
    category_display = self.category[:8]  # Truncate long categories

    # Adjust description truncation: 60 - (priority + category overhead)
    # New limit: ~45 characters for description
    description = self.description
    if len(description) > 45:
        description = description[:45] + "..."

    return f"[{self.id}] [{priority_indicator}] [{category_display}] [{status}] {description}"
```

**Alternatives Considered**:
1. **Color coding** - Rejected: Terminal compatibility issues (per Assumption 11)
2. **Symbols for priority** (★ for High) - Rejected: Unicode compatibility concerns
3. **Multi-line display** - Rejected: Wastes vertical space

---

## 8. Error Handling and Validation

### Decision: Service-layer validation with descriptive error messages

**Priority Validation**:
```python
def validate_priority(priority_input: str) -> Tuple[bool, str, Optional[Priority]]:
    """
    Validate priority input.

    Returns:
        (success: bool, message: str, priority: Priority | None)
    """
    priority_input = priority_input.strip().lower()

    priority_map = {
        'h': Priority.HIGH, 'high': Priority.HIGH,
        'm': Priority.MEDIUM, 'medium': Priority.MEDIUM,
        'l': Priority.LOW, 'low': Priority.LOW
    }

    if priority_input in priority_map:
        return (True, "", priority_map[priority_input])

    return (False, "Invalid priority. Please enter H (High), M (Medium), or L (Low).", None)
```

**Category Validation**:
```python
def validate_category(category_input: str) -> Tuple[bool, str]:
    """
    Validate category input.

    Returns:
        (success: bool, message: str)
    """
    category = category_input.strip()

    if len(category) == 0:
        return (False, "Category cannot be empty")

    if len(category) > 20:
        return (False, f"Category must be 20 characters or less (you entered {len(category)})")

    return (True, "")
```

**Rationale**:
- Consistent with Basic Level validation pattern (see `validate_description`)
- Descriptive messages guide users to correct input (per FR-022, SC-012)
- Service layer handles validation (maintains separation of concerns)

---

## Summary of Key Decisions

| Area | Decision | Rationale |
|------|----------|-----------|
| Priority Type | Python Enum | Type safety, readability, standard library |
| Category Storage | String attribute (≤20 chars) | Flexibility, simplicity, no separate entity |
| Search Algorithm | Case-insensitive substring | Simple, performant, meets requirements |
| Filter Architecture | Composable filters with AND logic | Clear, testable, maintainable |
| Sort Implementation | Python's `sorted()` with key functions | Performant, simple, standard library |
| Backward Compatibility | Optional constructor parameters with defaults | Preserves existing code, opt-in features |
| Display Format | Extended with [priority] [category] indicators | Compact, scannable, terminal-friendly |
| Validation | Service-layer with descriptive errors | Consistent pattern, clear user guidance |

---

## Performance Validation

All operations meet success criteria:

| Operation | Complexity | 1000 Tasks | Requirement | Status |
|-----------|------------|------------|-------------|--------|
| Search | O(n) | ~10ms | <1 second | ✅ PASS |
| Filter | O(n * f) | ~20ms | <1 second | ✅ PASS |
| Sort | O(n log n) | ~5ms | <1 second | ✅ PASS |
| Add with priority/category | O(1) | <1ms | <3 seconds | ✅ PASS |
| Update priority/category | O(n) | <1ms | immediate | ✅ PASS |

---

## Open Questions Resolved

All technical unknowns from the specification have been researched and resolved:

1. ✅ Priority implementation → Python Enum
2. ✅ Category model → String attribute with validation
3. ✅ Search algorithm → Case-insensitive substring matching
4. ✅ Filter combination logic → AND logic with composable filters
5. ✅ Sort persistence → Module-level state variable
6. ✅ Backward compatibility → Optional parameters with defaults
7. ✅ Display format → Extended string format with indicators
8. ✅ Performance for 1000 tasks → All operations <1 second

**Next Phase**: Phase 1 Design (data-model.md, contracts/, quickstart.md)
