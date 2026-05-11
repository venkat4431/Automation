# AutoFlow — Task Automation Dashboard

A full-stack automation management platform with a cyberpunk-themed UI.

## Tech Stack
- **Frontend**: Vanilla HTML/CSS/JS — Share Tech Mono + Exo 2 fonts, dark cyberpunk theme
- **Backend**: FastAPI (Python) — REST API with in-memory task store

## Features
- Live task monitoring with status badges (running / completed / idle / failed)
- Success rate progress bars per task
- Run or delete tasks manually
- Add new automation tasks (name, type, schedule)
- Real-time system log viewer
- Auto-refresh every 10 seconds

## Project Structure
```
automation/
├── backend/
│   ├── main.py           # FastAPI app
│   └── requirements.txt
└── frontend/
    └── index.html        # Single-file frontend
```

## Run Instructions

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend
Open `frontend/index.html` in a browser.
If backend is not running, the app shows realistic demo data automatically.

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/stats | Dashboard statistics |
| GET | /api/tasks | List all tasks |
| POST | /api/tasks | Create a new task |
| POST | /api/tasks/{id}/run | Manually run a task |
| DELETE | /api/tasks/{id} | Delete a task |
| GET | /api/logs | System logs |
