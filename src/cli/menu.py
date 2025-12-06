"""
CLI menu and user interaction for todo application.

Handles command-line interface, user input, and display formatting.
"""

from typing import Optional
from src.services import task_service
from src.services import date_service
from src.models.priority import Priority
from src.models.recurrence import Recurrence


# Module-level filter state variables
_keyword: Optional[str] = None
_status_filter: Optional[str] = None
_priority_filter: Optional[Priority] = None
_category_filter: Optional[str] = None


def display_menu() -> None:
    """Display the main menu with all available options."""
    print("\n" + "=" * 37)
    print("        Todo App - Main Menu")
    print("=" * 37)
    print("\n1. View all tasks")
    print("2. Add new task")
    print("3. Mark task complete/incomplete")
    print("4. Update task description")
    print("5. Delete task")
    print("6. Update task priority")
    print("7. Update task category")
    print("8. Update task due date")
    print("9. Search and filter tasks")
    print("10. Sort tasks")
    print("11. Exit")
    print()


def get_menu_choice() -> str:
    """
    Get and validate menu choice from user.

    Returns:
        String "1" through "11" representing valid menu choice
        Handles invalid input by reprompting
    """
    while True:
        choice = input("Enter your choice (1-11): ").strip()
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]:
            return choice
        print("X Invalid choice. Please enter a number between 1 and 11.")


def display_startup_notification() -> None:
    """
    Display startup notification for overdue and due-today tasks.

    Shows a banner with task reminders if there are any incomplete tasks
    that are overdue or due today. Does nothing if no such tasks exist.
    """
    tasks = task_service.get_all_tasks()
    notification = date_service.get_startup_notification(tasks)

    if notification is not None:
        print(notification)


def view_all_tasks() -> None:
    """Display all tasks or empty state message."""
    print("\n" + "=" * 37)
    print("           Your Tasks")
    print("=" * 37)
    print()

    tasks = task_service.get_sorted_tasks()

    if not tasks:
        print("No tasks yet. Add your first task to get started!")
    else:
        for task in tasks:
            print(task)

    # Display summary
    if tasks:
        complete_count = sum(1 for task in tasks if task.is_complete)
        incomplete_count = len(tasks) - complete_count
        print(f"\nTotal: {len(tasks)} task{'s' if len(tasks) != 1 else ''} ({complete_count} complete, {incomplete_count} incomplete)")
    else:
        print("\nTotal: 0 tasks")


def add_new_task() -> None:
    """Prompt user for task description, priority, and category, then add new task."""
    print()
    description = input("Enter task description: ").strip()

    # Prompt for priority with validation loop
    priority = None
    while priority is None:
        priority_input = input("Enter priority (H/M/L) or press Enter for Medium: ").strip()

        # Allow empty input for default
        if priority_input == "":
            priority = None  # Will use default in service layer
            break

        # Validate priority
        is_valid, error_msg, validated_priority = task_service.validate_priority(priority_input)
        if is_valid:
            priority = validated_priority
        else:
            print(f"\nX Error: {error_msg}")

    # Prompt for category with validation loop
    category = None
    while category is None:
        category_input = input("Enter category or press Enter for General: ").strip()

        # Allow empty input for default
        if category_input == "":
            category = None  # Will use default in service layer
            break

        # Validate category
        is_valid, error_msg, validated_category = task_service.validate_category(category_input)
        if is_valid:
            category = validated_category
        else:
            print(f"\nX Error: {error_msg}")

    # Prompt for due date with validation loop
    due_date = None
    while True:
        due_date_input = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()

        # Allow empty input to skip
        if due_date_input == "":
            due_date = None
            break

        # Validate due date
        is_valid, error_msg, validated_date = task_service.validate_due_date(due_date_input)
        if is_valid:
            due_date = validated_date
            break
        else:
            print(f"\nX Error: {error_msg}")

    # Prompt for recurrence pattern with validation loop
    recurrence = None
    while recurrence is None:
        recurrence_input = input("Enter recurrence (None/Daily/Weekly/Monthly or N/D/W/M) or press Enter for None: ").strip()

        # Allow empty input for default
        if recurrence_input == "":
            recurrence = None  # Will use default in service layer
            break

        # Validate recurrence
        is_valid, error_msg, validated_recurrence = task_service.validate_recurrence(recurrence_input)
        if is_valid:
            recurrence = validated_recurrence
        else:
            print(f"\nX Error: {error_msg}")

    success, message, task = task_service.add_task(description, priority, category, due_date, recurrence)

    print()
    if success:
        priority_display = task.priority.value if task else "Medium"
        category_display = task.category if task else "General"
        print(f"+ {message} [Priority: {priority_display}, Category: {category_display}]")
    else:
        print(f"X Error: {message}")


def toggle_task_complete() -> None:
    """Prompt user for task ID and toggle its completion status."""
    print()
    try:
        task_id_input = input("Enter task ID to toggle: ").strip()
        task_id = int(task_id_input)

        success, message = task_service.toggle_task_complete(task_id)

        print()
        if success:
            print(f"+ {message}")
        else:
            print(f"X Error: {message}")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def update_task_description() -> None:
    """Prompt user for task ID and new description, then update the task."""
    print()
    try:
        task_id_input = input("Enter task ID to update: ").strip()
        task_id = int(task_id_input)

        # Find and display current description
        task = task_service.find_task_by_id(task_id)
        if task is None:
            print(f"\nX Error: Task with ID {task_id} not found")
            return

        print(f'Current description: "{task.description}"')
        print()
        new_description = input("Enter new description: ").strip()

        success, message, old_description = task_service.update_task_description(task_id, new_description)

        print()
        if success:
            print(f"+ {message}")
            print(f'Old: "{old_description}"')
            print(f'New: "{new_description}"')
        else:
            print(f"X Error: {message}")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def delete_task() -> None:
    """Prompt user for task ID, confirm, and delete the task."""
    print()
    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        task_id = int(task_id_input)

        # Find and display task for confirmation
        task = task_service.find_task_by_id(task_id)
        if task is None:
            print(f"\nX Error: Task with ID {task_id} not found")
            return

        print(f"Task to delete: {task}")
        print()
        confirmation = input("Are you sure you want to delete this task? (y/n): ").strip().lower()

        if confirmation == 'y' or confirmation == 'yes':
            success, message, deleted_task = task_service.delete_task(task_id)
            print()
            if success:
                print(f"+ {message}")
            else:
                print(f"X Error: {message}")
        else:
            print(f"\nDeletion cancelled. Task {task_id} was not deleted.")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def update_task_priority() -> None:
    """Prompt user for task ID and new priority, then update the task priority."""
    print()
    try:
        task_id_input = input("Enter task ID to update priority: ").strip()
        task_id = int(task_id_input)

        # Find and display current priority
        task = task_service.find_task_by_id(task_id)
        if task is None:
            print(f"\nX Error: Task with ID {task_id} not found")
            return

        print(f"Current priority: {task.priority.value}")

        # Prompt for new priority with validation loop
        new_priority = None
        while new_priority is None:
            priority_input = input("Enter new priority (H/M/L): ").strip()

            # Validate priority
            is_valid, error_msg, validated_priority = task_service.validate_priority(priority_input)
            if is_valid:
                new_priority = validated_priority
            else:
                print(f"\nX Error: {error_msg}")

        success, message, old_priority = task_service.update_task_priority(task_id, new_priority)

        print()
        if success:
            print(f"+ {message}")
            print(f"Old: {old_priority}")
            print(f"New: {new_priority.value}")
        else:
            print(f"X Error: {message}")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def update_task_category() -> None:
    """Prompt user for task ID and new category, then update the task category."""
    print()
    try:
        task_id_input = input("Enter task ID to update category: ").strip()
        task_id = int(task_id_input)

        # Find and display current category
        task = task_service.find_task_by_id(task_id)
        if task is None:
            print(f"\nX Error: Task with ID {task_id} not found")
            return

        print(f'Current category: "{task.category}"')

        # Prompt for new category with validation loop
        new_category = None
        while new_category is None:
            category_input = input("Enter new category: ").strip()

            # Validate category
            is_valid, error_msg, validated_category = task_service.validate_category(category_input)
            if is_valid:
                new_category = validated_category
            else:
                print(f"\nX Error: {error_msg}")

        success, message, old_category = task_service.update_task_category(task_id, new_category)

        print()
        if success:
            print(f"+ {message}")
            print(f'Old: "{old_category}"')
            print(f'New: "{new_category}"')
        else:
            print(f"X Error: {message}")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def update_task_due_date() -> None:
    """Prompt user for task ID and new due date, then update the task due date."""
    print()
    try:
        task_id_input = input("Enter task ID to update due date: ").strip()
        task_id = int(task_id_input)

        # Find and display current due date
        task = task_service.find_task_by_id(task_id)
        if task is None:
            print(f"\nX Error: Task with ID {task_id} not found")
            return

        if task.due_date:
            print(f'Current due date: {task.due_date.strftime("%Y-%m-%d")}')
        else:
            print('Current due date: None')

        # Prompt for new due date with validation loop
        new_due_date = None
        while True:
            due_date_input = input("Enter new due date (YYYY-MM-DD) or press Enter to remove: ").strip()

            # Validate due date
            is_valid, error_msg, validated_date = task_service.validate_due_date(due_date_input)
            if is_valid:
                new_due_date = validated_date
                break
            else:
                print(f"\nX Error: {error_msg}")

        success, message = task_service.update_task_due_date(task_id, new_due_date)

        print()
        if success:
            print(f"+ {message}")
        else:
            print(f"X Error: {message}")
    except ValueError:
        print("\nX Error: Please enter a valid task number")


def search_and_filter_menu() -> None:
    """Display search and filter submenu and handle filter operations."""
    global _keyword, _status_filter, _priority_filter, _category_filter

    while True:
        print("\n" + "=" * 37)
        print("      Search and Filter Tasks")
        print("=" * 37)
        print()

        # Display current filters
        if _keyword or _status_filter or _priority_filter or _category_filter:
            filters = []
            if _keyword:
                filters.append(f'keyword="{_keyword}"')
            if _status_filter:
                filters.append(f"status={_status_filter}")
            if _priority_filter:
                filters.append(f"priority={_priority_filter.value}")
            if _category_filter:
                filters.append(f"category={_category_filter}")
            print(f"Current filters: {', '.join(filters)}")
        else:
            print("Current filters: None")

        print("\n1. Search by keyword")
        print("2. Filter by status")
        print("3. Filter by priority")
        print("4. Filter by category")
        print("5. Apply filters and view results")
        print("6. Clear all filters")
        print("7. Return to main menu")
        print()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            set_keyword_filter()
        elif choice == "2":
            set_status_filter()
        elif choice == "3":
            set_priority_filter()
        elif choice == "4":
            set_category_filter()
        elif choice == "5":
            apply_filters_and_display()
        elif choice == "6":
            clear_all_filters()
        elif choice == "7":
            break
        else:
            print("\nX Invalid choice. Please enter a number between 1 and 7.")


def set_keyword_filter() -> None:
    """Prompt user for search keyword."""
    global _keyword
    print()
    keyword_input = input("Enter search keyword (or press Enter to clear): ").strip()

    if keyword_input == "":
        _keyword = None
        print("\n+ Keyword filter cleared")
    else:
        _keyword = keyword_input
        print(f"\n+ Keyword filter set: '{_keyword}'")


def set_status_filter() -> None:
    """Prompt user for status filter."""
    global _status_filter
    print("\nFilter by status:")
    print("  1. All tasks")
    print("  2. Complete only")
    print("  3. Incomplete only")
    print()

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        _status_filter = None
        print("\n+ Status filter set: All tasks")
    elif choice == "2":
        _status_filter = "complete"
        print("\n+ Status filter set: Complete only")
    elif choice == "3":
        _status_filter = "incomplete"
        print("\n+ Status filter set: Incomplete only")
    else:
        print("\nX Invalid choice. Please enter 1, 2, or 3.")


def set_priority_filter() -> None:
    """Prompt user for priority filter."""
    global _priority_filter
    print("\nFilter by priority:")
    print("  1. All priorities")
    print("  2. High only")
    print("  3. Medium only")
    print("  4. Low only")
    print()

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        _priority_filter = None
        print("\n+ Priority filter set: All priorities")
    elif choice == "2":
        _priority_filter = Priority.HIGH
        print("\n+ Priority filter set: High only")
    elif choice == "3":
        _priority_filter = Priority.MEDIUM
        print("\n+ Priority filter set: Medium only")
    elif choice == "4":
        _priority_filter = Priority.LOW
        print("\n+ Priority filter set: Low only")
    else:
        print("\nX Invalid choice. Please enter 1, 2, 3, or 4.")


def set_category_filter() -> None:
    """Prompt user for category filter."""
    global _category_filter
    print()
    category_input = input("Enter category name to filter (or press Enter for all): ").strip()

    if category_input == "":
        _category_filter = None
        print("\n+ Category filter cleared (showing all)")
    else:
        _category_filter = category_input
        print(f"\n+ Category filter set: '{_category_filter}'")


def apply_filters_and_display() -> None:
    """Apply current filters and display results."""
    print("\n" + "=" * 37)
    print("        Filtered Results")
    print("=" * 37)
    print()

    # Apply filters
    filtered_tasks = task_service.filter_tasks(
        status=_status_filter,
        priority=_priority_filter,
        category=_category_filter,
        keyword=_keyword
    )

    if not filtered_tasks:
        print("No tasks match the current filter criteria.")
        print("\nTry adjusting your filters:")
        print("  • Remove or modify keyword search")
        print("  • Change status filter")
        print("  • Expand priority or category filters")
    else:
        for task in filtered_tasks:
            print(task)

        # Display summary
        complete_count = sum(1 for task in filtered_tasks if task.is_complete)
        incomplete_count = len(filtered_tasks) - complete_count
        print(f"\nTotal: {len(filtered_tasks)} task{'s' if len(filtered_tasks) != 1 else ''} ({complete_count} complete, {incomplete_count} incomplete)")

    # Display active filters
    if _keyword or _status_filter or _priority_filter or _category_filter:
        filters = []
        if _keyword:
            filters.append(f'keyword="{_keyword}"')
        if _status_filter:
            filters.append(f"status={_status_filter}")
        if _priority_filter:
            filters.append(f"priority={_priority_filter.value}")
        if _category_filter:
            filters.append(f"category={_category_filter}")
        print(f"Filters: {', '.join(filters)}")


def clear_all_filters() -> None:
    """Clear all filter criteria."""
    global _keyword, _status_filter, _priority_filter, _category_filter
    _keyword = None
    _status_filter = None
    _priority_filter = None
    _category_filter = None
    print("\n+ All filters cleared")


def sort_tasks_menu() -> None:
    """Display sort submenu and handle sort operations."""
    while True:
        print("\n" + "=" * 37)
        print("           Sort Tasks")
        print("=" * 37)
        print()

        # Display current sort
        current_sort = task_service._current_sort_order
        if current_sort is None:
            print("Current sort: Creation date (oldest first) [default]")
        else:
            field, reverse = current_sort
            if field == "priority":
                direction = "High → Low" if not reverse else "Low → High"
                print(f"Current sort: Priority ({direction})")
            elif field == "category":
                direction = "A-Z" if not reverse else "Z-A"
                print(f"Current sort: Category ({direction})")
            elif field == "created_at":
                direction = "newest first" if reverse else "oldest first"
                print(f"Current sort: Creation date ({direction})")
            elif field == "description":
                direction = "A-Z" if not reverse else "Z-A"
                print(f"Current sort: Description ({direction})")

        print("\n1. Sort by priority (High → Medium → Low)")
        print("2. Sort by priority (Low → Medium → High)")
        print("3. Sort by category (A-Z)")
        print("4. Sort by category (Z-A)")
        print("5. Sort by creation date (newest first)")
        print("6. Sort by creation date (oldest first)")
        print("7. Sort by description (A-Z)")
        print("8. Sort by description (Z-A)")
        print("9. Clear sort (return to default)")
        print("10. Return to main menu")
        print()

        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            task_service.set_sort_order("priority", False)
            print("\n+ Tasks sorted by priority (High → Low)")
        elif choice == "2":
            task_service.set_sort_order("priority", True)
            print("\n+ Tasks sorted by priority (Low → High)")
        elif choice == "3":
            task_service.set_sort_order("category", False)
            print("\n+ Tasks sorted by category (A-Z)")
        elif choice == "4":
            task_service.set_sort_order("category", True)
            print("\n+ Tasks sorted by category (Z-A)")
        elif choice == "5":
            task_service.set_sort_order("created_at", True)
            print("\n+ Tasks sorted by creation date (newest first)")
        elif choice == "6":
            task_service.set_sort_order("created_at", False)
            print("\n+ Tasks sorted by creation date (oldest first)")
        elif choice == "7":
            task_service.set_sort_order("description", False)
            print("\n+ Tasks sorted by description (A-Z)")
        elif choice == "8":
            task_service.set_sort_order("description", True)
            print("\n+ Tasks sorted by description (Z-A)")
        elif choice == "9":
            task_service.clear_sort_order()
            print("\n+ Sort cleared. Tasks shown in creation order (oldest first)")
        elif choice == "10":
            break
        else:
            print("\nX Invalid choice. Please enter a number between 1 and 10.")
