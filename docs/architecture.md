# System Architecture

Authored by: 杜钰霏 (database & data model owner)

## Overview

The system is a three-tier web application:

```
Browser (Vue.js kanban board)
        │  REST / JSON (fetch, CORS enabled)
        ▼
Flask application (blueprints: tasks, collab)
        │
        ▼
SQLAlchemy ORM
        │
        ▼
SQLite database (taskmanager.db)
```

## Front end

- Single-page application: `frontend/index.html` + `frontend/app.js`
- Vue.js 3 loaded from CDN — no npm / build step required
- Two runtime modes:
  - **API mode** — talks to the Flask backend via `fetch`
  - **Demo mode** — automatic fallback with sample data in `localStorage`
    when the backend is not reachable (e.g. the file is opened from disk)

## Back end

- `backend/app.py` — application factory (`create_app`), registers the two
  blueprints, enables CORS, serves the front end and the SQLite database.
- `backend/routes_tasks.py` — task workflow API (CRUD, move, assign, filters).
- `backend/routes_collab.py` — team collaboration API (users, comments).

## Data model (ER)

```
+----------------+         +----------------+         +-----------------+
|     User       |         |     Task       |         |    Comment      |
+----------------+         +----------------+         +-----------------+
| id (PK)        |1       N| id (PK)        |1       N| id (PK)         |
| username       |<--------| title          |<--------| task_id (FK)    |
| display_name   |         | description    |         | author_id (FK)  |
| email          |         | status         |         | body            |
| created_at     |         | priority       |         | created_at      |
+----------------+         | due_date       |         +-----------------+
                           | assignee_id(FK)|
                           | created_at     |
                           | updated_at     |
                           +----------------+
```

- A `User` can be assigned many `Task`s; a `Task` can have many `Comment`s.
- Deleting a `Task` cascades to its `Comment`s (`cascade="all, delete-orphan"`).

## Database

- SQLite file `taskmanager.db` created automatically on first run
  (`backend/database.py::init_db`).
- Tables are created with `db.create_all()`; seed data (4 members, 6 tasks,
  3 comments) is inserted when the database is empty.

## Error handling

- Validation errors return `400` with a JSON `{"error": ...}` message.
- Missing resources return `404`.
- The front end displays these messages in an alert.
