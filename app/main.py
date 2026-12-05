from fastapi import FastAPI, HTTPException
from app.schemas import TaskCreate, TaskResponse, TaskUpdate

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


# Update Task API
@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate):

    # Find the task using its ID
    for task in tasks:

        if task.id == task_id:

            # Get only the fields supplied by the user
            update_data = task_data.model_dump(exclude_unset=True)

            # Update the task fields
            updated_task = task.model_copy(update=update_data)

            # Replace the old task with the updated task
            task_index = tasks.index(task)
            tasks[task_index] = updated_task

            return updated_task

    # If task ID does not exist
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Delete Task API
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    # Find the task using its ID
    for task in tasks:

        if task.id == task_id:

            # Remove the task from the list
            tasks.remove(task)

            return {
                "message": "Task deleted successfully",
                "task_id": task_id
            }

    # If task ID does not exist
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
