# REST API Documentation

Authored by: 刘偌晗 (QA / documentation owner)

Base URL: `http://127.0.0.1:5000/api` — all responses are JSON.

## Tasks

### List tasks

`GET /api/tasks`

Optional query filters: `status` (`todo|in_progress|done`), `priority`
(`low|medium|high`), `assignee_id`.

```json
{ "tasks": [ { "id": 1, "title": "...", "status": "todo", ... } ] }
```

### Create task

`POST /api/tasks`

```json
{ "title": "Fix login page", "description": "...", "priority": "high",
  "due_date": "2026-11-28", "assignee_id": 2 }
```

`title` is required. Returns the created task with status `201`.

### Get / Update / Delete task

- `GET /api/tasks/<id>` — returns one task or `404`.
- `PUT /api/tasks/<id>` — update any editable field (title, description,
  status, priority, due_date, assignee_id). `assignee_id: null` unassigns.
- `DELETE /api/tasks/<id>` — deletes the task and its comments.

### Move task between columns

`POST /api/tasks/<id>/move`

```json
{ "status": "in_progress" }
```

### Assign / unassign task

`PUT /api/tasks/<id>/assign`

```json
{ "assignee_id": 3 }        // or null to unassign
```

## Team collaboration

### List team members

`GET /api/users`

### Comments

- `GET /api/tasks/<id>/comments` — comments oldest first.
- `POST /api/tasks/<id>/comments`

```json
{ "body": "Looks good!", "author_id": 2 }
```

## Health check

`GET /api/health` → `{ "status": "ok", "service": "task-manager" }`

## Validation

- Invalid status / priority / missing title / missing comment body / unknown
  assignee → `400` with `{ "error": "..." }`.
- Unknown task id → `404` with `{ "error": "task not found" }`.
