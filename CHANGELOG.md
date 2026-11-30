# Changelog

All notable changes to the Task Manager project.

## [1.0.0] - 2026-11-30

### Added
- Kanban board UI with three columns (To Do / In Progress / Done) and drag & drop.
- Task CRUD API backed by SQLite (Flask + SQLAlchemy).
- Task status transitions (`/api/tasks/<id>/move`).
- Task assignment to team members (`/api/tasks/<id>/assign`).
- Team comments on tasks (`/api/tasks/<id>/comments`).
- Filtering by status, priority and search text.
- Demo mode fallback so the front end runs without the backend.
- Full documentation: README, architecture, workflow, API and debugging log.
- Makefile targets: install, init-db, run, test, coverage, clean.
- Issue tracker (`ISSUES.md`) and this changelog.

### Fixed
- B-001: assignee_id caused HTTP 500 on task update.
- B-002: empty comment bodies were accepted by the API.
- B-003: deleting a task left orphan comments.
