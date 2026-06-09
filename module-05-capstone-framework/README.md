# Module 5 — The Capstone Framework

> This is where it all comes together. Everything from Modules 1–4 — pytest fixtures, httpx + pydantic, Playwright, xdist and CI — assembled into **one production-shaped repo**: a single FastAPI app that serves a JSON **API** and the **HTML UI** that calls it, tested through two lenses that share one `conftest.py`, run in parallel, and gated by one CI workflow. In the Java world this was two Maven modules — a REST Assured suite here, a Selenium suite there. Here it's one repo, one run.

## What you'll own by the end

- Read an integrated API + UI repo layout — one app, two test layers, no split-module ceremony.
- Understand the **shared live-server fixture** seam: one running app instance feeding both httpx and Playwright.
- Run both layers under `-n auto` safely — each xdist worker binds its own port (the Module 4 lesson, applied).
- Wire **one CI pipeline** for both layers, emitting a single unified JUnit-XML report.
- Fill in a scaffolded **migration retrospective** with your own anonymized enterprise numbers.

## Prerequisites

- Modules 1–4 — pytest/fixtures, httpx + pydantic, Playwright, xdist/CI. This module assembles all of it; it adds no new mappings, just the integration.

## Lessons

| # | Lesson | What it shows |
|---|--------|---------------|
| 01 | [One Repo, Two Layers](https://www.halmurattahir.com/course/python-for-java-sdets/01-one-repo-two-layers) | The reference architecture & layout — why one repo beats two split Maven modules |
| 02 | [The Shared-Fixture Seam](https://www.halmurattahir.com/course/python-for-java-sdets/02-the-shared-fixture-seam) | The `live_server` fixture feeding both httpx and Playwright; port 0 = per-worker safe |
| 03 | [API + UI in One Parallel Run](https://www.halmurattahir.com/course/python-for-java-sdets/03-api-and-ui-in-one-parallel-run) | `-n auto` across both layers — and the speedup it buys |
| 04 | [One Pipeline for Both Layers](https://www.halmurattahir.com/course/python-for-java-sdets/04-one-pipeline-for-both-layers) | The unified CI workflow — browser install, both layers, one JUnit-XML report |
| 05 | [Migration Retrospective](https://www.halmurattahir.com/course/python-for-java-sdets/05-migration-retrospective) | A scaffold for your real numbers — moving a Selenium-Java + REST Assured suite to this |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code) — one runnable framework, not a toy:

- [`src/store/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code/src/store) — **the app**: `app.py` (the FastAPI endpoints, and serves the UI), `models.py` (pydantic), `catalog.py`, `static/index.html` (the store UI that calls the API).
- [`tests/api/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code/tests/api) — the **API layer**: httpx + pydantic, validating bodies and error paths.
- [`tests/ui/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code/tests/ui) — the **UI layer**: Playwright driving the page that calls the same API.
- [`tests/pages/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code/tests/pages) — the page object the UI layer uses.
- [`tests/conftest.py`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-05-capstone-framework/code/tests/conftest.py) — the **seam**: `live_server` (uvicorn on an OS-assigned port, unique per xdist worker), `api_client` (httpx), and the Playwright page-object fixture.
- [`.github/workflows/ci.yml`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-05-capstone-framework/code/.github/workflows/ci.yml) — one pipeline for both layers (reference only — not at repo root, won't run here).
- [`java-reference/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-05-capstone-framework/code/java-reference) — the "before": `pom-api/` (REST Assured), `pom-ui/` (Selenium), and `testng.xml` — the two separate Maven modules this capstone collapses into one.

**Get the code:**

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-05-capstone-framework/code
```

```bash
uv run playwright install chromium   # one-time: the browser the UI layer drives
uv run pytest                        # all layers, serial
uv run pytest -n auto                # API + UI in parallel — each worker gets its own live server
```

---

Module 5 is the last core module of `python-for-java-sdets`. The optional typing bonus — **What You Lose and How to Get It Back (mypy + pydantic + ruff)** — closes the course: [Bonus — Typing the Compiler Back →](https://www.halmurattahir.com/course/python-for-java-sdets/01-type-hints-are-signatures).
