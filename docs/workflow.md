# Agile Workflow & Sprint History

Authored by: 杜钰霏 (PM / documentation owner)

## Process

The team followed a lightweight Scrum-inspired process over the sprint
(27 Nov – 30 Nov 2026):

- **Product backlog** — tracked in `ISSUES.md` (requirements, user stories and bugs).
- **Sprint planning** — each member picked backlog items at the start of the sprint.
- **Daily updates** — short commit messages per item (Conventional Commits).
- **Sprint review** — end of sprint: CHANGELOG entry + version tag.

## Kanban board inside Git

Our own tool mirrors the team process:

| Column        | Meaning                          |
|---------------|----------------------------------|
| To Do         | Backlog items not started        |
| In Progress   | Currently being worked on        |
| Done          | Merged / verified / documented   |

## Git workflow

- **Main branch** (`main`) always stays green — tests pass before merge.
- **Feature branches** for larger items, merged with `--no-ff`.
- **Commit message convention** (Conventional Commits):

```
<type>(<scope>): <subject>

types: feat, fix, docs, test, build, chore, style
```

- **Tags** mark releases (e.g. `v1.0.0`).

## Sprint history

| Date | Author    | Work                                                     |
|------|-----------|----------------------------------------------------------|
| 27 Nov | 刘偌晗  | Initial commit: package init and collaboration routes    |
| 27 Nov | 关童心  | SQLAlchemy data models (`User/Task/Comment`)             |
| 28 Nov | 关童心  | Flask application factory, blueprint registration        |
| 28 Nov | 刘偌晗  | Test package with shared pytest fixtures                 |
| 29 Nov | 关童心  | Task CRUD, status transitions and assignment             |
| 29 Nov | 刘偌晗  | API integration tests and model unit tests               |
| 30 Nov | 邓涵萌  | Kanban board page and Vue app logic                      |
| 30 Nov | 杜钰霏  | Project config, database setup and documentation          |
| 30 Nov | 刘偌晗  | Task workflow API tests, final layout reorganising       |

## Definition of Done

- Code committed with a Conventional Commit message
- Tests pass (`make test`)
- Documentation updated where behaviour changed
- Issue status updated in `ISSUES.md`
