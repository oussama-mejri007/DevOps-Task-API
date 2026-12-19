
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(
    title="Task Management API",
    description="A REST API for managing tasks",
    version="1.0.0"
)
Instrumentator().instrument(app).expose(app)

# Task data model
class Task(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

# Temporary database
tasks = {}
next_id = 1

# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}

# Health endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}

# Create a task
@app.post("/tasks", status_code=201)
def create_task(task: Task):
    global next_id
    tasks[next_id] = task
    result = {"id": next_id, **task.model_dump()}
    next_id += 1
    return result

# Get all tasks
@app.get("/tasks")
def get_tasks():
    return [
        {"id": task_id, **task.model_dump()}
        for task_id, task in tasks.items()
    ]

# Get one task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, **tasks[task_id].model_dump()}

# Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[task_id] = task
    return {"id": task_id, **task.model_dump()}

# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return {"message": "Task deleted successfully"}
