from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

from app.enums import TaskStatus, TaskPriority, ProjectStatus

# -- Shared ----
class Tag(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    color: str = Field(default="#3b82f6", pattern=r"^#[0-9a-fA-F]{6}$")

class ProjectCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100, description="Project name")
    description: str = Field(default="", max_length=500)
    status: ProjectStatus = Field(default=ProjectStatus.planning)
    tags: list[Tag] = Field(default=[])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Website Redesign",
                    "description": "Full redesign of the marketing site",
                    "status": "active",
                    "tags": [{"name": "frontend", "color": "#3b82f6"}],
                }
            ]
        }
    }

class ProjectUpdate(BaseModel):
    """ All fields are optional - client only sends what they want to update """
    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    status: Optional[ProjectStatus] = None
    tags: Optional[list[Tag]] = None

class ProjectOut(BaseModel):
    id: int
    name: str
    description: str
    status: ProjectStatus
    tags: list[Tag]
    created_at: datetime


# --- Task ---
class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(default="", max_length=1000)
    status: TaskStatus = Field(default=TaskStatus.open)
    priority: TaskPriority = Field(default=TaskPriority.medium)
    project_id: int

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Design the homepage",
                    "description": "Create wireframes and final mockups",
                    "status": "open",
                    "priority": "high",
                    "project_id": 1,
                }
            ]
        }
    }


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None


class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority
    project_id: int
    created_at: datetime