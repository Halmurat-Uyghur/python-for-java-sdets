# Module 4 — Parallel & CI the Python Way

> TestNG taught you to parallelize with `parallel="methods"` and `threadPoolSize`, and Surefire taught you to report it. This module maps that muscle memory onto **pytest-xdist** (the parallel runner) and **GitHub Actions** (the pipeline) — and shows you exactly where your `ThreadLocal` reflex stops applying, because xdist workers are separate **processes**, not threads.

## What you'll own by the end

- Run any suite in parallel with `pytest -n auto` — your `threadPoolSize`, as one flag.
- Understand the **GIL and the process model**: why xdist forks workers instead of spawning threads.
- Know why a `scope="session"` fixture runs once **per worker** (not once globally), and how to isolate shared external state with `tmp_path` / `worker_id`.
- Wire a **GitHub Actions** workflow with `uv` + a Python version **matrix** — your Jenkinsfile, declarative.
- Emit **JUnit-XML** that CI already knows how to read — the same schema Surefire produces.

## Prerequisites

- Module 1 (pytest fixtures, parametrize, markers). The parallel demos reuse all of it.
- You've run TestNG parallel suites (`parallel="methods"`, `thread-count`) and shipped them through Surefire / Jenkins — `ThreadLocal<WebDriver>` is muscle memory.

## Lessons

| # | Lesson | The Java → Python translation |
|---|---|---|
| 01 | [xdist Is Your Thread Pool](https://www.halmurattahir.com/course/python-for-java-sdets/01-xdist-is-your-thread-pool) | `testng.xml parallel="methods"` / `threadPoolSize` → `pytest -n auto` |
| 02 | [The GIL & Why Processes](https://www.halmurattahir.com/course/python-for-java-sdets/02-the-gil-and-why-processes) | JVM threads + `ThreadLocal` → the GIL + **process** workers |
| 03 | [Your Thread-Safety Tricks Break Here](https://www.halmurattahir.com/course/python-for-java-sdets/03-thread-safety-tricks-break) | `ThreadLocal<WebDriver>` → per-worker fixtures; shared external state is the real enemy |
| 04 | [pytest in GitHub Actions](https://www.halmurattahir.com/course/python-for-java-sdets/04-pytest-in-github-actions) | Surefire + Jenkins → GitHub Actions (`uv` + matrix) |
| 05 | [JUnit-XML Reports CI Reads](https://www.halmurattahir.com/course/python-for-java-sdets/05-junit-xml-reports-ci-reads) | Surefire XML / Maven reports → `--junitxml` (same format!) |
| 06 | [Capstone: Parallel & Green in CI](https://www.halmurattahir.com/course/python-for-java-sdets/06-capstone-parallel-green-in-ci) | a flaky-under-`-n` suite → isolated, parallel-safe, green in Actions |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-04-parallel-and-ci/code) — a tiny pure **Store SUT** (`line_total` / `cart_total`, fast enough to parallelize cleanly) plus a demo suite that proves the points: parametrized fast tests for the `-n` speedup, and two opt-in **breakage demos** (the session-fixture-per-worker gotcha and a shared-file collision, BAD → FIXED). An illustrative [`.github/workflows/ci.yml`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-04-parallel-and-ci/code/.github/workflows/ci.yml) lives in the module's `code/` (reference only — it's not at repo root, so GitHub won't run it). The TestNG/Jenkins "before" lives in [`code/jenkins-reference/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-04-parallel-and-ci/code/jenkins-reference): `testng.xml` (`parallel="methods"`), a `Jenkinsfile`, and `DriverFactory.java` (`ThreadLocal<WebDriver>` — the trick xdist makes unnecessary).

### Get the code

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-04-parallel-and-ci/code

uv run pytest            # default: demos deselected → green
uv run pytest -n auto    # the same suite, in parallel across your cores
uv run pytest -m demo    # opt into the parallel-gotcha demonstrations
```

## Lesson template

Same as Module 1: **The translation** → **You'll be able to** → **The Java reflex** (TestNG / Surefire / `ThreadLocal` from `jenkins-reference/`) → **The Python way** (xdist / Actions / JUnit-XML from the repo) → **Run it** → **The gotcha** → **Your turn** → **Recap**.
