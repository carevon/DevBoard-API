from typing import Optional
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException


from app.enums import TaskStatus, TaskPriority, ProjectStatus
from app.schemas import (
    ProjectCreate, ProjectUpdate, ProjectOut,
    TaskCreate, TaskUpdate, TaskOut,
)

app = FastAPI(
    title='DevBoard API',
    description='A project & task management API built with FastAPI',
    version='0.3.0'
)

# ---- Mock DB (plain dicts until Week 2) ----

PROJECTS: list[dict] = [
    {
        "id": 1,
        "name": "Website Redesign",
        "description": "Full redesign of the marketing site",
        "status": "active",
        "tags": [{"name": "frontend", "color": "#3b82f6"}],
        "created_at": datetime.now(timezone.utc),
    },
    {
        "id": 2,
        "name": "Mobile App",
        "description": "iOS and Android app",
        "status": "planning",
        "tags": [],
        "created_at": datetime.now(timezone.utc),
    },
]

TASKS: list[dict] = [
    {
        "id": 1, "project_id": 1, "title": "Design homepage",
        "description": "", "status": "open", "priority": "high",
        "created_at": datetime.now(timezone.utc),
    },
    {
        "id": 2, "project_id": 1, "title": "Write copy",
        "description": "", "status": "in_progress", "priority": "medium",
        "created_at": datetime.now(timezone.utc),
    },
    {
        "id": 3, "project_id": 1, "title": "SEO audit",
        "description": "", "status": "done", "priority": "low",
        "created_at": datetime.now(timezone.utc),
    },
]

# Simple auto-increment counters
project_id_counter = 3
task_id_counter = 4


# -------- HEALTH --------
@app.get('/', tags=['Health'])
async def health_check():
    """
    Check if the API is up and running
    :return:
    """
    return {"status": "ok", "message": "Welcome to DevBoard API"}

# -------- PROJECTS  --------

@app.get('/projects', tags=['Projects'])
def get_projects(status: Optional[ProjectStatus] = None):
    """Return a stub list of projects"""
    filtered = PROJECTS
    if status:
        filtered = [p for p in PROJECTS if p["status"] == status.value]
    return filtered

@app.get('/projects/archived', tags=['Projects'])
def get_projects_archived():
    """Return a stub list of archived projects"""
    filtered = [p for p in PROJECTS if p['status'] == 'archived']
    return filtered

@app.get('/projects/{project_id}', tags=['Projects'])
def get_project(project_id: int):
    """Return a stub project for a specific project"""
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project ID was not found.")
    return project

@app.post("/projects", tags=["Projects"], response_model=ProjectOut, status_code=201)
def create_project(payload: ProjectCreate):
    """Create a new project."""
    global project_id_counter
    project_id_counter += 1

    new_project = {
        "id": project_id_counter,
        **payload.model_dump(),
        "created_at": datetime.now(timezone.utc),
    }
    PROJECTS.append(new_project)
    return new_project


@app.put("/projects/{project_id}", tags=["Projects"], response_model=ProjectOut)
def update_project(project_id: int, payload: ProjectUpdate):
    """
    Update a project. Only send the fields you want to change.
    Unset fields stay as they are.
    """
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # model_dump(exclude_unset=True) only returns fields the client actually sent
    updates = payload.model_dump(exclude_unset=True)
    project.update(updates)
    return project


@app.delete("/projects/{project_id}", tags=["Projects"], status_code=204)
def delete_project(project_id: int):
    """Delete a project."""
    global PROJECTS
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    PROJECTS = [p for p in PROJECTS if p["id"] != project_id]


# -------- TASKS  --------

@app.get('/tasks', tags=['Tasks'])
def get_task(
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        skip: int = 0,
        limit: int = 10,
):
    """Return a stub task for a specific project"""
    results = TASKS

    if status:
        results = [t for t in TASKS if t['status'] == status.value]
    if priority:
        results = [t for t in TASKS if t['priority'] == priority.value]

    return results[skip : skip + limit]


@app.get('/projects/{project_id}/tasks', tags=['Tasks'])
def get_tasks_for_project(
        project_id: int,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
):
    """Return a stub tasks for a specific project"""
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project ID was not found.")
    results = []
    for task in TASKS:
        if task["project_id"] == project_id:
            results.append(task)

    if status:
        results = [t for t in results if t['status'] == status.value]
    if priority:
        results = [t for t in results if t['priority'] == priority.value]
    return results

@app.get('/projects/{project_id}/tasks/{task_id}', tags=['Tasks'])
def get_task_for_project(project_id: int, task_id: int):
    """Return a stub task for a specific project"""
    task = next((t for t in TASKS if t['project_id'] == project_id and t['id'] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task ID was not found.")
    return task


@app.post("/tasks", tags=["Tasks"], response_model=TaskOut, status_code=201)
def create_task(payload: TaskCreate):
    """Create a new task inside an existing project."""
    global task_id_counter

    project = next((p for p in PROJECTS if p["id"] == payload.project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    task_id_counter += 1
    new_task = {
        "id": task_id_counter,
        **payload.model_dump(),
        "created_at": datetime.now(timezone.utc),
    }
    TASKS.append(new_task)
    return new_task


@app.put("/tasks/{task_id}", tags=["Tasks"], response_model=TaskOut)
def update_task(task_id: int, payload: TaskUpdate):
    """Update a task. Only send the fields you want to change."""
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    updates = payload.model_dump(exclude_unset=True)
    task.update(updates)
    return task


@app.delete("/tasks/{task_id}", tags=["Tasks"], status_code=204)
def delete_task(task_id: int):
    """Delete a task."""
    global TASKS
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    TASKS = [t for t in TASKS if t["id"] != task_id]