# Data Model: Task

Represents a single todo item.

## Attributes

- **id** (`int`): A unique identifier, auto-generated and sequential.
- **title** (`str`): The description of the task. Cannot be empty.
- **completed** (`bool`): The completion status. Defaults to `False`.
