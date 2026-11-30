# Contributing Guide

Thanks for contributing to the Task Manager project.

## Team

| Member    | Primary area          |
|-----------|-----------------------|
| 杜钰霏    | Database & data model |
| 关童心    | Backend API           |
| 邓涵萌    | Frontend kanban       |
| 刘偌晗    | QA, tests & docs      |

## Git conventions

1. **Commit messages** — Conventional Commits:

   ```
   feat(ui): add drag and drop between columns
   fix(api): resolve assignee before setting foreign key
   docs(readme): add quick start section
   test(api): cover move endpoint
   ```

2. **Branching** — work on a feature branch, then merge to `main` with
   `--no-ff`:

   ```bash
   git checkout -b feature/<name>
   # ... commits ...
   git checkout main
   git merge --no-ff feature/<name>
   ```

3. **Keep `main` green** — run `make test` before merging; all tests must pass.

4. **Changelog & issues** — update `CHANGELOG.md` and `ISSUES.md` for every
   user-visible change.

## Code style

- Python: PEP 8, type hints where helpful, docstrings on public functions.
- JS: consistent 2-space indentation, meaningful names.
- Validate API inputs server-side; never trust the client.

## Definition of done

- Tests pass
- Documentation updated
- Commit follows the convention
- Issue / changelog updated
