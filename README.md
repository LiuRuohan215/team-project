# Task Manager — Personal / Team Task Management System

A full-stack task management web application built for the **Engineering Workflow
and DevOps** group assignment. It combines a **Flask + SQLite** REST API with a
**Vue.js** kanban board front end, following an Agile workflow managed entirely
with Git.

## Features

- **Kanban board** with three columns: To Do / In Progress / Done
- **Create, edit, delete tasks** with title, description and priority
- **Due dates** with overdue highlighting
- **Task assignment** to team members
- **Drag & drop** to move tasks between columns
- **Team comments** on every task
- **Filtering** by status, priority and search text

## Tech stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Backend  | Python 3, Flask, Flask-SQLAlchemy |
| Database | SQLite                            |
| Frontend | Vue.js 3 (CDN, no build step)     |
| Testing  | pytest                            |
| Build    | Makefile                          |
| VCS      | Git (Conventional Commits)        |

## Quick start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python run.py

# 3. Open the kanban board
#    http://127.0.0.1:5000
```

> **Offline demo:** the front end (`frontend/index.html`) can also be opened
> directly in a browser. Without the backend it automatically switches to
> **Demo Mode** with built-in sample data, so the UI is always demonstrable.

## Project structure

```
task-manager/
├── backend/
│   ├── app.py            # Flask app factory, CORS, static serving
│   ├── database.py       # SQLite init + seed data
│   ├── models.py         # User / Task / Comment models
│   ├── routes_tasks.py   # Task CRUD + status transitions
│   └── routes_collab.py  # Users + comments API
├── frontend/
│   ├── index.html        # Kanban board page (Vue.js)
│   └── app.js            # Vue app logic (API + demo fallback)
├── tests/
│   ├── conftest.py
│   ├── test_models.py    # model unit tests
│   ├── test_tasks_api.py # task API integration tests
│   └── test_collab_api.py# collaboration API tests
├── docs/
│   ├── architecture.md
│   ├── workflow.md
│   ├── api.md
│   └── debugging.md
├── ISSUES.md             # issue backlog & bug tracking
├── CHANGELOG.md
├── CONTRIBUTING.md
├── Makefile
├── requirements.txt
└── run.py
```

## Team & division of work

| Member      | Role                    | Responsibility                            |
|-------------|-------------------------|-------------------------------------------|
| 杜钰霏      | Database & data model   | SQLite schema, SQLAlchemy models, seed    |
| 关童心      | Backend API & task flow | Flask app, task CRUD, status transitions  |
| 邓涵萌      | Frontend kanban board   | Vue.js board UI, drag & drop, modals      |
| 刘偌晗      | Collaboration & QA      | comments API, pytest suite, documentation |

See `docs/workflow.md` for the sprint history.

## Running the tests

```bash
make test          # or: python -m pytest -v
make coverage      # pytest with coverage report
```

See `Makefile` for all targets (`install`, `init-db`, `run`, `test`, `coverage`, `clean`).

## REST API overview

| Method | Endpoint                        | Description                 |
|--------|---------------------------------|-----------------------------|
| GET    | `/api/tasks`                    | List tasks (with filters)   |
| POST   | `/api/tasks`                    | Create a task               |
| GET    | `/api/tasks/<id>`               | Get one task                |
| PUT    | `/api/tasks/<id>`               | Update a task               |
| DELETE | `/api/tasks/<id>`               | Delete a task               |
| POST   | `/api/tasks/<id>/move`          | Move task between columns   |
| PUT    | `/api/tasks/<id>/assign`        | Assign / unassign a task    |
| GET    | `/api/users`                    | List team members           |
| GET    | `/api/tasks/<id>/comments`      | List comments               |
| POST   | `/api/tasks/<id>/comments`      | Post a comment              |
| GET    | `/api/health`                   | Health check                |

Full details in `docs/api.md`.

---

*Engineering Workflow and DevOps group assignment — Personal/Team Task Management System*

**Current version: 1.0.0 (released 2026-11-30)**
