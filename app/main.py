from fastapi import FastAPI

app = FastAPI(
    title='DevBoard API',
    description='A project & task management API built with FastAPI',
    version='0.1.0'
)

@app.get('/', tags=['Health'])
async def health_check():
    """
    Check if the API is up and running
    :return:
    """
    return {"status": "ok", "message": "Welcome to DevBoard API"}

@app.get('/projects', tags=['Projects'])
def get_projects():
    """Return a stub list of projects"""
    return [
        {"id": 1, "name": "FinOS", "status": "active"},
        {"id": 2, "name": "Carteirinha", "status": "active"},
        {"id": 3, "name": "neo", "status": "active"},
    ]

@app.get('/projects/{project_id}', tags=['Projects'])
def get_project(project_id: int):
    """Return a stub project for a specific project"""
    return {"id": project_id, "name": "FinOS", "status": "active"}


@app.get('/projects/{project_id}/tasks/{task_id}', tags=['Projects'])
def get_task(project_id: int, task_id: int):
    """Return a stub task for a specific project"""
    return {"project_id": project_id, "task_id": task_id, "status": "active"}