# Rules.md - MSSRB Rules

## Implementation Rules
- Python 3.13 terminal application only.
- Python standard library only.
- No external libraries, APIs, web services, databases, payment gateways, or card/bank handling.
- Persistent data must be CSV/text files under `data/`.
- Preserve OOP layer separation:
  - `boundary`: terminal input/output only
  - `controller`: use-case orchestration
  - `service`: business rules
  - `repository`: CSV persistence
  - `entity`: domain data/behaviour
  - `validator`: validation
  - `util`: constants/helpers

## Unsupported Features
Do not implement unsupported roles, admin price editing, manual availability status as source of truth, equipment inventory quantity, password change/reset, external payment, or dashboards beyond simple histories.

## Commands
Run app:

```powershell
python main.py
```

Run tests:

```powershell
python -m unittest discover -s tests
```

## Handoff and Commit Discipline
- Update `docs/HANDOFF.md` after every meaningful slice.
- Update `docs/TRACEABILITY_MATRIX.md` and diagrams when code behaviour changes.
- Run tests before commit.
- Commit coherent local changes only.
- Do not push.
