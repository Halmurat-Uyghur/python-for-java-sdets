# Module 5 — the capstone reference framework

One FastAPI app serving a JSON **API** and the **HTML UI** that calls it, tested through two
lenses that share one `conftest.py`: **httpx + pydantic** (API) and **Playwright** (UI). One
`pytest` run exercises both layers; `-n auto` runs them in parallel; one `ci.yml` gates them.

```bash
uv run playwright install chromium   # one-time: the browser the UI layer drives
uv run pytest                 # all layers, serial
uv run pytest tests/api       # just the API layer (no browser)
uv run pytest -m ui           # just the UI layer (Playwright)
uv run pytest -n auto         # API + UI in parallel (each worker gets its own live server)
uv run pytest --junitxml=results.xml # the CI-readable report
```

## Layout

- `src/store/` — the app: `app.py` (API + serves the UI), `models.py` (pydantic), `catalog.py`, `static/index.html` (the UI).
- `tests/conftest.py` — the **seam**: `live_server` (uvicorn on an OS-assigned port — unique per xdist worker), `api_client` (httpx), `store` (Playwright page object).
- `tests/api/` — httpx + pydantic tests. `tests/ui/` — Playwright tests. `tests/pages/` — the page object.
- `.github/workflows/ci.yml` — one pipeline for both layers (reference only — not repo root, won't run here).
- `java-reference/` — the "before": `pom-api/` (REST Assured), `pom-ui/` (Selenium), and `testng.xml` — two separate Maven modules the capstone collapses into one repo.
