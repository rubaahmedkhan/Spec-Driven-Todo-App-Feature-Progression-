"""
Todo App - Main Entry Point

Phase I: In-Memory CLI Todo Application
Basic Level - Core Essentials

This application provides a command-line interface for managing todo tasks
during a single session. All tasks are stored in memory and lost on exit.
"""

from src.cli.menu import (
    display_menu,
    get_menu_choice,
    display_startup_notification,
    view_all_tasks,
    add_new_task,
    toggle_task_complete,
    update_task_description,
    delete_task,
    update_task_priority,
    update_task_category,
    update_task_due_date,
    search_and_filter_menu,
    sort_tasks_menu
)


def main() -> None:
    """
    Main application loop.

    Displays menu, gets user choice, executes corresponding action, and repeats
    until user selects exit option.
    """
    # Show startup notification for overdue/due-today tasks (only on first iteration)
    display_startup_notification()

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            view_all_tasks()
        elif choice == "2":
            add_new_task()
        elif choice == "3":
            toggle_task_complete()
        elif choice == "4":
            update_task_description()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            update_task_priority()
        elif choice == "7":
            update_task_category()
        elif choice == "8":
            update_task_due_date()
        elif choice == "9":
            search_and_filter_menu()
        elif choice == "10":
            sort_tasks_menu()
        elif choice == "11":
            print("\nThank you for using Todo App. All tasks have been cleared from memory.")
            print("Goodbye!\n")
            break


if __name__ == "__main__":
    main()
