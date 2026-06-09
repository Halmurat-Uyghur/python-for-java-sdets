# Module 0 — reference code (`store`)

The same `store` domain the later modules test (`money`, `catalog`, `cart`), built here with **pure language features** — no third-party deps, no pytest. Module 1 adds the pytest suite over this exact code.

## Run an example

```bash
uv run python examples/03_loops.py    # uv resolves a .venv and runs — no activate step
```

Each `examples/NN_*.py` is the runnable source the matching lesson quotes. Run them all:

```bash
for f in examples/0*.py; do echo "== $f =="; uv run python "$f"; done
```

## Lint

```bash
uv run ruff check .
```

## Layout

- `src/store/` — `money.py`, `catalog.py`, `cart.py`, `errors.py` (the domain)
- `examples/` — one script per lesson (00–07)
- `java-reference/` — the Java "before" each translation maps from
