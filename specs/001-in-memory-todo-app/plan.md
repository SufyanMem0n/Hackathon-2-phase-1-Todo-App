# Implementation Plan: In-Memory Python Console Todo App

**Branch**: `001-in-memory-todo-app` | **Date**: 2026-01-02 | **Spec**: [specs/001-in-memory-todo-app/spec.md](spec.md)
**Input**: Feature specification from `specs/001-in-memory-todo-app/spec.md`

## Summary
This plan outlines the architecture and implementation steps for a console-based Todo application. The application will be built using Python 3.13+ and the standard library only, with all data stored in memory. The architecture will be layered to separate concerns and allow for future expansion.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Python Standard Library only)
**Storage**: In-memory Python dictionary
**Testing**: Manual validation based on acceptance criteria in `spec.md`
**Target Platform**: Console
**Project Type**: Single project
**Constraints**: No persistence, no web frameworks, no async, no external libraries. `uv` will be used for environment management.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Spec-Driven Development**: This plan originates from a clear specification.
- [x] **Deterministic & Verifiable**: The outcomes of the console application are predictable and testable.
- [x] **Incremental Evolution**: The proposed architecture is simple and layered, ready for future extension (e.g., swapping the storage layer).
- [x] **AI-Native Discipline**: N/A for this phase, but the spec-driven approach lays the groundwork.
- [x] **Production-Grade Mindset**: The design follows clean architecture and separation of concerns.

## Project Structure

### Documentation (this feature)

```text
specs/001-in-memory-todo-app/
├── plan.md              # This file
├── spec.md              # The feature specification
├── data-model.md        # Data model definitions
├── quickstart.md        # Instructions to run the app
└── tasks.md             # Implementation tasks
```

### Source Code (repository root)
```text
src/
├── __init__.py
├── models.py         # Contains the Task data class
├── domain.py         # Business logic for task operations
├── storage.py        # In-memory storage implementation
├── cli.py            # Command-line interface logic
└── main.py           # Application entry point
.gitignore
README.md
requirements.txt
```
**Structure Decision**: A single project structure is chosen for simplicity and clarity, with modules clearly separating concerns (models, domain logic, storage, and presentation).

## Architecture Sketch

The application will use a simple, 3-layered architecture:

1.  **CLI Layer (`cli.py`)**: This is the user-facing layer. It is responsible for:
    *   Parsing user commands (add, view, update, delete, complete).
    *   Reading user input.
    *   Printing output to the console.
    *   Handling invalid command errors.
    *   It will delegate actual work to the Domain Layer.

2.  **Domain Layer (`domain.py`)**: This layer contains the core business logic.
    *   It defines the core operations (e.g., `create_task`, `update_task_title`).
    *   It enforces business rules (e.g., a task must have a title).
    *   It is completely independent of the CLI and Storage layers.
    *   It will interact with the Storage Layer to persist and retrieve data.

3.  **Storage Layer (`storage.py`)**: This layer handles data persistence.
    *   For Phase I, it will implement a runtime-only, in-memory store using a Python dictionary.
    *   It will expose a simple interface (e.g., `get_task`, `save_task`, `get_all_tasks`, `delete_task`).
    *   It will manage the auto-incrementing of task IDs.
    *   This layer can be swapped out in a future phase for a database implementation with minimal changes to other layers.

## Decisions Needing Documentation

### 1. Data Structure for Storing Tasks
-   **Options Considered**:
    1.  `list` of `Task` objects.
    2.  `dict` mapping task IDs to `Task` objects.
-   **Selected Option**: `dict` mapping task IDs to `Task` objects.
-   **Reasoning**: A dictionary provides O(1) average time complexity for lookups, updates, and deletions by ID. This is more efficient than a list, which would require O(n) scans to find a task by ID. This is crucial for the update, delete, and complete operations.

### 2. ID Generation Strategy
-   **Options Considered**:
    1.  `uuid.uuid4()`
    2.  A simple integer counter.
-   **Selected Option**: A simple integer counter.
-   **Reasoning**: For a simple, human-facing console application, sequential integers (1, 2, 3...) are more user-friendly and easier to type than long UUIDs. The storage layer will maintain a private counter (`_last_id`) to ensure uniqueness.

### 3. Command Parsing Approach
-   **Options Considered**:
    1.  A large `if/elif/else` block in the main loop.
    2.  A dictionary mapping command strings to handler functions.
    3.  Using the `argparse` standard library module.
-   **Selected Option**: A dictionary mapping command strings to handler functions.
-   **Reasoning**: This approach is more scalable and readable than a long `if/elif` chain. It provides a clean way to add new commands without increasing the cyclomatic complexity of the main loop. `argparse` is overkill for this simple command structure and is better suited for complex command-line tools with many flags and sub-commands.

### 4. Error Handling Strategy
-   **Options Considered**:
    1.  Let exceptions bubble up to the main loop.
    2.  Custom exceptions for business logic errors (e.g., `TaskNotFound`).
-   **Selected Option**: Custom exceptions.
-   **Reasoning**: Defining custom, specific exceptions like `TaskNotFound` or `InvalidTaskData` in the domain layer allows the CLI layer to catch them and display user-friendly error messages. This decouples the domain logic from the presentation of errors. For example, `domain.py` raises `TaskNotFound`, and `cli.py` catches it and prints "Error: Task with ID X not found."

## Testing Strategy (Mandatory)
Validation will be performed by executing manual checks that correspond to the acceptance criteria in `spec.md`.

-   **Validation Checks**:
    -   **Add Task**: Run `add <title>`, then `view`. The new task must appear.
    -   **Update Task**: Run `add "task 1"`, then `update 1 "new title"`, then `view`. The title must be updated.
    -   **Delete Task**: Run `add "task 1"`, then `delete 1`, then `view`. The task must be gone.
    -   **Mark Complete**: Run `add "task 1"`, then `complete 1`, then `view`. The status must be `[x]`. Run `complete 1` again, then `view`. The status must be `[ ]`.
    -   **Restart App**: Add tasks, close the app, and restart it. Run `view`. The task list must be empty.
-   **Quality Checks**:
    -   Enter an invalid command (e.g., `remove`). The app must show a help message and not crash.
    -   Try to `update`, `delete`, or `complete` a non-existent ID. The app must show a "Task not found" error and not crash.
    -   The console output for all commands must be clear and readable.

## Phases

### Phase 0: Research
No research is required. The technology stack is minimal and well-understood (Python standard library).

### Phase 1: Design & Contracts

-   **data-model.md**: A file will be created to formally define the `Task` entity:
    ```markdown
    # Data Model: Task

    Represents a single todo item.

    ## Attributes

    - **id** (`int`): A unique identifier, auto-generated and sequential.
    - **title** (`str`): The description of the task. Cannot be empty.
    - **completed** (`bool`): The completion status. Defaults to `False`.
    ```
-   **contracts/**: Not applicable for this phase, as there is no external API.
-   **quickstart.md**: A file will be created with instructions:
    ```markdown
    # Quickstart: In-Memory Todo App

    ## Prerequisites
    - Python 3.13+
    - `uv` installed (`pip install uv`)

    ## Setup
    1. Create and activate a virtual environment:
       `uv venv`
       `source .venv/bin/activate` (Linux/macOS) or `.venv\Scripts\activate` (Windows)

    ## Running the Application
    `python src/main.py`
    ```