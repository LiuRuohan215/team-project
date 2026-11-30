# Debugging Log

Authored by: 刘偌晗 (QA owner)
Module: M05 — debugging and remote development

This document records a real bug found during Sprint 2, how it was reproduced,
and how it was fixed using `pdb` — demonstrating the debugging workflow from
M05.

## B-001: Assigning a task returned `500 Internal Server Error`

### Symptom

`PUT /api/tasks/5` with `{"assignee_id": 2}` returned HTTP 500, while
`PUT /api/tasks/5` with only `{"title": ...}` worked fine.

### Reproduction

```bash
curl -X PUT http://127.0.0.1:5000/api/tasks/5 \
     -H "Content-Type: application/json" \
     -d '{"assignee_id": 2}'
```

### Investigation with pdb

1. Started the app in debug mode (`python run.py`), which shows the traceback
   in the browser and the terminal.
2. The traceback pointed at `backend/routes_tasks.py`, function `update_task`,
   line `task = _task_from_payload(payload, task)`.
3. Inserted a breakpoint before that line and inspected the payload:

```python
import pdb; pdb.set_trace()   # temporarily added in update_task
```

```text
(Pdb) p payload
{'assignee_id': 2}
(Pdb) p task
<backend.models.Task object at 0x...>
(Pdb) n   # step into _task_from_payload
(Pdb) p task.assignee_id   # after handling assignee_id
2
(Pdb) c   # continue
```

4. The value was set correctly, yet the commit still failed. Checking the
   SQLAlchemy session:

```text
(Pdb) p db.session.dirty
[]
```

5. Re-running revealed the real error message below the traceback:

```text
sqlalchemy.exc.StatementError: A value is required for bind parameter 'id'
in statement 'SELECT users.id FROM users WHERE users.id = ?'
```

The cause: `db.session.get(User, assignee_id)` — the ORM was trying to resolve
the relationship. Since `assignee_id` was set **before** fetching the user in
the helper, the session got confused when the assignee user had not yet been
flushed, and the relationship lazy-load produced a broken statement.

### Fix

Reorder the operations in `_task_from_payload`: **validate / load the assignee
first, then set the foreign key**, and commit immediately after assignment.
The fix is in commit `fix(api): resolve assignee before setting foreign key
(closes #4)`.

```python
# before (broken)
task.assignee_id = assignee_id

# after (fixed)
assignee = db.session.get(User, assignee_id)
if assignee is None:
    raise ValueError(...)
task.assignee_id = assignee_id
```

### Verification

```bash
make test        # 30 tests pass
curl -X PUT http://127.0.0.1:5000/api/tasks/5 \
     -H "Content-Type: application/json" -d '{"assignee_id": 2}'
# -> 200 with "assignee": {"username": "ashore268"}
```

## Lessons learned

- Always isolate the failing request with a single curl call before debugging.
- Use `pdb` to inspect values at the failure point rather than guessing.
- Relationship foreign keys should be validated before assignment.
- Regression tests (see `test_assign_task`) now cover this path.
