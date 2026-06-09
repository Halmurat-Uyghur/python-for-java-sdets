# Bonus module — reference repo (the type-safety net)

How a Java SDET recovers javac's net in Python: **type hints** (signatures), **mypy --strict**
(the compile-time check, moved to the editor/CI), **pydantic** (the runtime boundary static
types can't give you), and **ruff** (the linter/inspections). `src/` is mypy-strict + ruff clean;
the `examples/` files are deliberately broken, run explicitly to watch the tools catch them.

```bash
uv run mypy --strict src                       # the type gate — clean
uv run ruff check src                          # the warnings gate — clean
uv run mypy examples/mypy_catches_this.py      # watch mypy flag a str-for-int and a None deref
uv run python examples/pydantic_boundary.py    # pydantic parses good JSON, rejects bad
uv run ruff check examples/ruff_before.py      # unused import, mutable default, == None
```

## Layout

- `src/store/` — the clean, fully typed domain (`money.py`, `orders.py`, `models.py`).
- `examples/` — the broken demos (mypy / pydantic / ruff), run explicitly.
- `.pre-commit-config.yaml` + `.github/workflows/typecheck.yml` — the gate (capstone): `ruff check src` then `mypy --strict src`.
- `java-reference/Money.java` — the javac + Bean Validation "before".
