from fastapi import FastAPI
from app.schemas import TaskCreate, TaskResponse

# Create FastAPI application
app = FastAPI(
    title="TaskFlow API",
    description="A smart task management platform",
    version="1.0.0"
)

# Temporary storage for tasks
tasks = []

# Automatically generated task ID
next_task_id = 1


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to TaskFlow!",
        "status": "Application is running"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Create Task API
@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate):

    global next_task_id

    new_task = TaskResponse(
        id=next_task_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
        status="Pending"
    )

    tasks.append(new_task)

    next_task_id += 1

    return new_task


# Get All Tasks API
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    return tasks