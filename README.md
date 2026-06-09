# Python Test Automation for Java SDETs

> **You already automate in Java. This isn't a Python course — it's a translation layer.**
> Get to production-grade pytest, Playwright-Python, and httpx/pydantic API testing in days, not the months it takes a beginner.

This course assumes you own the craft: TestNG, Selenium/Playwright-Java, REST Assured, Maven/Gradle, parallel execution, CI. It refuses to teach you what a loop is. Every lesson starts from a tool you already know and maps it onto its Python equivalent — and flags the handful of places the mapping lies.

**The written lessons live on the site:** [halmurattahir.com/course/python-for-java-sdets](https://www.halmurattahir.com/course/python-for-java-sdets). This repo carries each module's **runnable reference code** — the Python suites every lesson teaches against, with the Java "before" code beside them.

## Who this is for

A senior SDET / QA engineer with real Java automation mileage who needs Python *now* — because the team is standardizing on it, the infra/data/AI side of testing lives there, or you're done being single-language. If you've never written a test in your life, this is the wrong course; start with [Python Essentials for SDETs](https://www.halmurattahir.com/course/python-essentials-for-sdets), then come back.

## The modules

| # | Module | The translation |
|---|---|---|
| 0 | **[Python the Language, for Java SDETs](https://www.halmurattahir.com/course/python-for-java-sdets/module-0)** | collections, comprehensions, `@dataclass`, exceptions, type hints — mapped from the Java you know |
| 1 | **[pytest Is TestNG, Translated](https://www.halmurattahir.com/course/python-for-java-sdets/module-1)** | `@BeforeMethod`/`@DataProvider`/`groups` → fixtures/`parametrize`/markers |
| 2 | **[API Testing Without REST Assured](https://www.halmurattahir.com/course/python-for-java-sdets/module-2)** | REST Assured → `httpx` + `pydantic`; Jackson/POJO → `BaseModel`; contract tests with schemathesis |
| 3 | **[Playwright in Python](https://www.halmurattahir.com/course/python-for-java-sdets/module-3)** | same engine, sync API, POM-as-fixtures, trace viewer |
| 4 | **[Parallel & CI the Python Way](https://www.halmurattahir.com/course/python-for-java-sdets/module-4)** | TestNG thread pool → `pytest-xdist` (processes, GIL); Surefire/Jenkins → GitHub Actions + JUnit-XML |
| 5 | **[The Capstone Framework](https://www.halmurattahir.com/course/python-for-java-sdets/module-5)** | one repo: API + UI + parallel + CI, the reference architecture |
| ★ | **[Bonus: What You Lose and How to Get It Back](https://www.halmurattahir.com/course/python-for-java-sdets/bonus)** | the type system, recovered with type hints + mypy + pydantic + ruff |

## How the course is built

Each module is a folder containing:
- `README.md` — the module curriculum (objectives, prerequisites, lesson map, the graded exercise).
- `code/` — a **real, runnable reference repo** every lesson teaches against. You run it, break it, and extend it. (A `*-reference/` folder shows the exact Java "before" each translation starts from.)

Every command in the lessons is verified against these repos — pytest 9.0.3 / Python 3.14 at the time of writing.

## Running any module's code

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-01-pytest-is-testng/code
uv run pytest            # uv resolves the deps into a .venv and runs — no activate step
```

Don't have `uv`? One install, and it manages Python itself:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh                                # macOS / Linux
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"  # Windows
```
