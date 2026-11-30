# Issue & Bug Tracker

Tracked throughout the sprint (27 – 30 Nov 2026).

## Legend

- **Status:** `todo` → `in_progress` → `done`
- **Priority:** high / medium / low
- **Labels:** `feature`, `bug`, `docs`, `test`

## Product backlog (user stories)

| ID  | Title                                      | Priority | Labels   | Status |
|-----|--------------------------------------------|----------|----------|--------|
| #1  | As a user, I can create a task with title, description, priority and due date | high | feature | done |
| #2  | As a user, I can see tasks on a kanban board with To Do / In Progress / Done columns | high | feature | done |
| #3  | As a user, I can drag a task card to another column | high | feature | done |
| #4  | As a manager, I can assign a task to a team member | high | feature | done |
| #5  | As a team member, I can comment on a task | medium | feature | done |
| #6  | As a user, I can filter tasks by priority and search by text | medium | feature | done |
| #7  | As a user, I can see overdue tasks highlighted | low | feature | done |
| #8  | As a developer, I can run the full test suite with one command | medium | test | done |
| #9  | As a developer, the project can be built with a Makefile | medium | build | done |

## Bugs found & fixed

| ID  | Description                                     | Found by | Fixed in                          | Status |
|-----|-------------------------------------------------|----------|-----------------------------------|--------|
| B-001 | `PUT /api/tasks/<id>` with `assignee_id` returns 500 | 刘偌晗 | `fix(api): validate assignee before assignment` | done |
| B-002 | Empty comment body still created a comment      | 刘偌晗 | `fix(collab): reject empty comment bodies`       | done |

See `docs/debugging.md` for the full debugging session of B-001.

## Open issues

None — all backlog items completed for v1.0.0.
