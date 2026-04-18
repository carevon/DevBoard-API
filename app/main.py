from typing import Optional

from fastapi import FastAPI


from app.enums import ProjectStatus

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
    return {"id": project_id, "name": "FinOS", "status": "active"}


@app.get('/projects/{project_id}/tasks/{task_id}', tags=['Projects'])
def get_task(project_id: int, task_id: int):
    """Return a stub task for a specific project"""
    return {"project_id": project_id, "task_id": task_id, "status": "active"}