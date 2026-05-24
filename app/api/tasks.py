from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.models import Task
from app.queue.connection import task_queue
from app.memory.store import search_memory

router = APIRouter()

class TaskRequest(BaseModel):
    task_type: str
    input_text: str

@router.post("/tasks")
def create_task(request: TaskRequest, db: Session = Depends(get_db)):
    task = Task(
        task_type=request.task_type,
        input_text=request.input_text,
        status="pending"
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    task_queue.enqueue("app.workers.ai_worker.process_task", task.id)

    return {
        "task_id": task.id,
        "status": task.status,
        "message": "Task submitted and queued"
    }

@router.get("/tasks")
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(Task).order_by(Task.created_at.desc()).all()
    return [
        {
            "task_id": task.id,
            "status": task.status,
            "task_type": task.task_type,
            "input_text": task.input_text,
            "output_text": task.output_text,
            "created_at": str(task.created_at)
        }
        for task in tasks
    ]

@router.get("/tasks/{task_id}")
def get_task(task_id: str, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {
        "task_id": task.id,
        "status": task.status,
        "task_type": task.task_type,
        "input_text": task.input_text,
        "output_text": task.output_text,
        "created_at": task.created_at
    }

@router.get("/memory/search")
def search_memories(query: str, limit: int = 5):
    results = search_memory(query, limit)
    return {"query": query, "results": results}