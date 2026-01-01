from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """Represents a single task in the to-do list."""
    title: str
    id: Optional[int] = None
    completed: bool = False

