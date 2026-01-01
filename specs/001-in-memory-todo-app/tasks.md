# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `specs/001-in-memory-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)
**Purpose**: Project initialization and basic structure.

- [x] T001 Create project directory structure: `src/` and `tests/` folders.
- [x] T002 Initialize Python environment using `uv venv` and create `requirements.txt`.
- [x] T003 Create empty Python module files: `src/models.py`, `src/storage.py`, `src/domain.py`, `src/cli.py`, `src/main.py`.
- [x] T004 [P] Create `.gitignore` file with standard Python exclusions.
- [x] T005 [P] Create `README.md` with project title and quickstart instructions.

---

## Phase 2: Foundational (Blocking Prerequisites)
**Purpose**: Core data models and storage contracts that must exist before features can be built.

- [x] T006 Define the `Task` data class in `src/models.py` with `id: int`, `title: str`, `completed: bool` attributes.
- [x] T007 [P] Define custom exceptions `TaskNotFound` and `InvalidTaskData` in `src/domain.py`.
- [x] T008 Implement the in-memory storage class in `src/storage.py` with a dictionary to hold tasks and a counter for IDs.
- [x] T009 Implement the `save_task` method in `src/storage.py`.
- [x] T010 Implement the `get_task` method in `src/storage.py`.
- [x] T011 Implement the `get_all_tasks` method in `src/storage.py`.
- [x] T012 Implement the `delete_task` method in `src/storage.py`.

**Checkpoint**: Foundation ready. The data model is defined and the storage layer can perform basic CRUD operations on its internal dictionary.

---

## Phase 3: User Story 1 & 2 - Add and View Tasks (Priority: P1) 🎯 MVP
**Goal**: Allow users to add tasks and see their current list of tasks.
**Independent Test**: Run the app, use the `add` command, then use the `view` command to verify the task was added correctly.

### Implementation for User Story 1 & 2
- [x] T013 [US1] Implement `add_task` function in `src/domain.py` that takes a title, creates a `Task` object, and saves it using the storage layer.
- [x] T014 [US2] Implement `get_all_tasks` function in `src/domain.py` that retrieves all tasks from the storage layer.
- [x] T015 [US1, US2] Implement the main application loop in `src/main.py` that listens for user input.
- [x] T016 [US1, US2] Implement the command parser in `src/cli.py` to handle `add` and `view` commands.
- [x] T017 [US1, US2] Implement the `handle_add_task` function in `src/cli.py` to get user input and call the `add_task` domain function.
- [x] T018 [US1, US2] Implement the `handle_view_tasks` function in `src/cli.py` to call the `get_all_tasks` domain function and format the output for the console.
- [x] T019 [US1, US2] Integrate the CLI handlers with the main loop in `src/main.py` to make `add` and `view` commands functional.

**Checkpoint**: MVP is complete. Users can add tasks and view the entire list.

---

## Phase 4: User Story 3, 4, 5 - Update, Mark Complete, and Delete (Priority: P2)
**Goal**: Allow users to manage existing tasks by updating, completing, or deleting them.
**Independent Test**: Add a task. Use `update` to change its title. Use `complete` to toggle its status. Use `delete` to remove it. Verify each step with `view`.

### Implementation for User Story 3, 4, & 5
- [x] T020 [US3] Implement `update_task` function in `src/domain.py` that finds a task by ID and changes its title.
- [x] T021 [US4] Implement `toggle_task_completion` function in `src/domain.py` that finds a task by ID and inverts its `completed` status.
- [x] T022 [US5] Implement `delete_task` function in `src/domain.py` that removes a task by ID.
- [x] T023 [P] [US3, US4, US5] Add `update`, `complete`, and `delete` to the command parser in `src/cli.py`.
- [x] T024 [US3] Implement `handle_update_task` in `src/cli.py` to get task ID and new title from the user and call the domain function.
- [x] T025 [US4] Implement `handle_toggle_task` in `src/cli.py` to get task ID from the user and call the domain function.
- [x] T026 [US5] Implement `handle_delete_task` in `src/cli.py` to get task ID from the user and call the domain function.
- [x] T027 [US3, US4, US5] Implement error handling in the CLI functions to catch `TaskNotFound` exceptions and print user-friendly messages.

**Checkpoint**: All 5 core features are now functional.

---

## Phase 5: Polish & Cross-Cutting Concerns
**Purpose**: Finalize the application, add tests, and improve robustness.
- [x] T028 [P] Implement unit tests for all domain functions in `tests/test_domain.py`. Ensure business logic is correct.
- [x] T029 [P] Implement unit tests for the storage layer in `tests/test_storage.py`.
- [x] T030 Implement a help command in `src/cli.py` that lists all available commands and their usage.
- [x] T031 Refine all console output in `src/cli.py` for clarity and readability.
- [x] T032 Validate all steps in `quickstart.md` to ensure they are accurate.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must complete before all other phases.
- **Phase 2 (Foundational)** depends on Phase 1.
- **Phase 3 (Add/View)** depends on Phase 2. This is the MVP.
- **Phase 4 (Update/Complete/Delete)** depends on Phase 3.
- **Phase 5 (Polish)** depends on all previous phases.

Tasks within each phase should be completed in order, unless marked with `[P]`.
