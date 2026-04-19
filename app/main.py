from typing import Optional

from fastapi import FastAPI, HTTPException


from app.enums import ProjectStatus, TaskStatus, TaskPriority

app = FastAPI(
    title='DevBoard API',
    description='A project & task management API built with FastAPI',
    version='0.2.0'
)

MOCK_PROJECTS = [
    {"id": 1, "name": "FinOS", "status": "active"},
    {"id": 2, "name": "Carteirinha", "status": "completed"},
    {"id": 3, "name": "neo", "status": "active"},
]

MOCK_TASKS = [
    {"id": 1, "project_id": 1, "title": "Design homepage", "status": "open", "priority": "high"},
    {"id": 2, "project_id": 1, "title": "Write copy", "status": "in_progress", "priority": "medium"},
    {"id": 3, "project_id": 1, "title": "SEO audit", "status": "done", "priority": "low"},
    {"id": 4, "project_id": 1, "title": "Setup repo", "status": "open", "priority": "high"},
    {"id": 5, "project_id": 1, "title": "Define stack", "status": "open", "priority": "medium"},
]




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
    filtered = MOCK_PROJECTS
    if status:
        filtered = [p for p in MOCK_PROJECTS if p["status"] == status.value]
    return filtered

@app.get('/projects/archived', tags=['Projects'])
def get_projects_archived():
    """Return a stub list of archived projects"""
    filtered = [p for p in MOCK_PROJECTS if p['status'] == 'archived']
    return filtered

@app.get('/projects/{project_id}', tags=['Projects'])
def get_project(project_id: int):
    """Return a stub project for a specific project"""
    project = next((p for p in MOCK_PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project ID was not found.")
    return project


# -------- PROJECTS  --------

@app.get('/tasks', tags=['Tasks'])
def get_task(
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        skip: int = 0,
        limit: int = 10,
):
    """Return a stub task for a specific project"""
    results = MOCK_TASKS

    if status:
        results = [t for t in MOCK_TASKS if t['status'] == status.value]
    if priority:
        results = [t for t in MOCK_TASKS if t['priority'] == priority.value]

    return results[skip : skip + limit]


@app.get('/projects/{project_id}/tasks', tags=['Tasks'])
def get_tasks_for_project(
        project_id: int,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
):
    """Return a stub tasks for a specific project"""
    project = next((p for p in MOCK_PROJECTS if p["id"] == project_id), None)
    if not project:
        raise HTTPException(status_code=404, detail="Project ID was not found.")
    results = []
    for task in MOCK_TASKS:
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
    task = next((t for t in MOCK_TASKS if t['project_id'] == project_id and t['id'] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task ID was not found.")
    return task
