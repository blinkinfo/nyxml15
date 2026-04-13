# Sanity Check Report

Date: 2026-04-13 (UTC)

## Scope (top to bottom)

1. **Project metadata & packaging**
   - Reviewed `pyproject.toml` and cross-checked runtime requirement with README prerequisites.
2. **Entrypoint and startup flow**
   - Reviewed `main.py` startup sequence (`init_db` -> migration/cleanup -> scheduler start -> unresolved recovery).
3. **Core domain modules**
   - Spot-reviewed `core/`, `db/`, and `ml/` modules for obvious control-flow and import issues.
4. **Tests and syntax integrity**
   - Ran unit tests and repository-wide Python bytecode compilation.

## Findings

### 1) Python version requirement mismatch (fixed)

- **Issue:** `pyproject.toml` declared `requires-python = ">=3.14"`, while README documents Python `3.10+`.
- **Risk:** Prevents install/resolution on otherwise supported runtimes and creates deployment confusion.
- **Fix applied:** Updated `requires-python` to `>=3.10` to match documented support.

## Commands Run

```bash
pytest -q
python -m compileall -q .
```

## Results

- `pytest -q`: **PASS** — 20 tests passed.
- `python -m compileall -q .`: **PASS** — no syntax/bytecode compilation errors.

## Notes

- This pass is a **codebase sanity check** (metadata consistency, startup-flow review, tests, syntax checks).
- It does **not** validate live external integrations requiring credentials/network side effects (Telegram API, Polymarket API, Polygon RPC).
