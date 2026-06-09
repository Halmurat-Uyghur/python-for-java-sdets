# Module 4 — reference suite (parallel & CI)

A small `store` SUT plus a test suite built to show how pytest parallelizes and how it breaks. Run it:

```bash
uv run pytest                       # fast green — demos & slow tests deselected by default
uv run pytest -m slow               # the 8 sleepy tests (serial)
uv run pytest -m slow -n auto       # ...the same, parallel — watch the wall-clock drop
uv run pytest -m demo -s -n 2       # the parallel GOTCHAS (session fixture per worker, file collision)
uv run pytest --junitxml=results.xml   # the CI-readable report
```

## Layout

- `src/store/pricing.py` — the tiny SUT.
- `tests/test_pricing.py` — fast unit tests + `@pytest.mark.slow` ones (the `-n` speedup demo).
- `tests/test_parallel_safe.py` — independent tests; green under `-n auto`.
- `tests/demo_session_fixture.py` — `@pytest.mark.demo`: a session fixture that runs once **per worker**.
- `tests/demo_shared_file.py` — `@pytest.mark.demo`: a shared-file collision (BAD) and the `tmp_path` fix (FIXED).
- `.github/workflows/ci.yml` — a complete GitHub Actions workflow. **Reference only** — it's not at the repo root, so GitHub won't run it.
- `jenkins-reference/` — the Java/Surefire/Jenkins "before": `testng.xml`, `Jenkinsfile`, `DriverFactory.java`.

The `demo` and `slow` markers are deselected by default (see `pyproject.toml` `addopts`) so the everyday run is a quick green.
