from enum import Enum


class TaskStatus(Enum):
    open = "open"
    in_progress = "in_progress"
    done = "done"

class TaskPriority(Enum):
    low = "low"
    medium = "medium"
    high = "high"

class ProjectStatus(Enum):
    planning = "planning"
    active = "active"
    completed = "completed"
    archived = "archived"