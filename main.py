from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uuid
import datetime
import random

app = FastAPI(title="AutoFlow API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── In-memory store ───────────────────────────────────────────────────────────
tasks_db = [
    {"id": str(uuid.uuid4()), "name": "Scrape product prices", "type": "web_scraper", "status": "completed", "schedule": "every 1h", "last_run": "2025-05-11 09:00", "runs": 142, "success_rate": 98.6},
    {"id": str(uuid.uuid4()), "name": "Email report sender", "type": "email", "status": "running", "schedule": "every day 8am", "last_run": "2025-05-11 08:00", "runs": 30, "success_rate": 100.0},
    {"id": str(uuid.uuid4()), "name": "Database backup", "type": "database", "status": "idle", "schedule": "every night 2am", "last_run": "2025-05-11 02:00", "runs": 365, "success_rate": 99.7},
    {"id": str(uuid.uuid4()), "name": "API data sync", "type": "api_sync", "status": "failed", "schedule": "every 30m", "last_run": "2025-05-11 11:30", "runs": 88, "success_rate": 91.2},
    {"id": str(uuid.uuid4()), "name": "File organizer", "type": "file_system", "status": "completed", "schedule": "every 6h", "last_run": "2025-05-11 06:00", "runs": 210, "success_rate": 100.0},
]

logs_db = [
    {"timestamp": "2025-05-11 11:32", "task": "API data sync", "level": "error", "message": "Connection timeout after 30s"},
    {"timestamp": "2025-05-11 11:00", "task": "Scrape product prices", "level": "info", "message": "Scraped 1,240 products successfully"},
    {"timestamp": "2025-05-11 10:30", "task": "API data sync", "level": "error", "message": "Rate limit exceeded"},
    {"timestamp": "2025-05-11 09:00", "task": "Scrape product prices", "level": "info", "message": "Scraped 1,198 products successfully"},
    {"timestamp": "2025-05-11 08:00", "task": "Email report sender", "level": "info", "message": "Report sent to 14 recipients"},
    {"timestamp": "2025-05-11 06:00", "task": "File organizer", "level": "info", "message": "Organized 347 files into 12 folders"},
    {"timestamp": "2025-05-11 02:00", "task": "Database backup", "level": "info", "message": "Backup completed: 2.4 GB archived"},
]

class TaskCreate(BaseModel):
    name: str
    type: str
    schedule: str

class TaskUpdate(BaseModel):
    status: Optional[str] = None
    schedule: Optional[str] = None

# ── Routes ────────────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {"message": "AutoFlow API running"}

@app.get("/api/stats")
def get_stats():
    total = len(tasks_db)
    running = sum(1 for t in tasks_db if t["status"] == "running")
    failed = sum(1 for t in tasks_db if t["status"] == "failed")
    avg_success = round(sum(t["success_rate"] for t in tasks_db) / total, 1)
    return {
        "total_tasks": total,
        "running": running,
        "failed": failed,
        "avg_success_rate": avg_success,
        "total_runs_today": random.randint(480, 520),
    }

@app.get("/api/tasks")
def get_tasks():
    return tasks_db

@app.post("/api/tasks")
def create_task(task: TaskCreate):
    new_task = {
        "id": str(uuid.uuid4()),
        "name": task.name,
        "type": task.type,
        "status": "idle",
        "schedule": task.schedule,
        "last_run": "Never",
        "runs": 0,
        "success_rate": 0.0,
    }
    tasks_db.append(new_task)
    return new_task

@app.post("/api/tasks/{task_id}/run")
def run_task(task_id: str):
    task = next((t for t in tasks_db if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task["status"] = "running"
    task["last_run"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    task["runs"] += 1
    logs_db.insert(0, {
        "timestamp": task["last_run"],
        "task": task["name"],
        "level": "info",
        "message": f"Task manually triggered and started",
    })
    return {"message": f"Task '{task['name']}' started", "task": task}

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: str):
    global tasks_db
    task = next((t for t in tasks_db if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks_db = [t for t in tasks_db if t["id"] != task_id]
    return {"message": "Task deleted"}

@app.get("/api/logs")
def get_logs():
    return logs_db
