# Module 3 — Playwright in Python for Playwright-Java Engineers

> This is the module you'll move through fastest. The Playwright API is the *same engine* you already drive from Java or TypeScript — locators, auto-waiting, web-first assertions, codegen, the trace viewer all transfer 1:1. The only genuinely new thing is how Playwright meets pytest: the `page` **fixture** that replaces your `@BeforeMethod` browser setup, and page objects injected instead of inherited.

## What you'll own by the end

- Drive a browser from pytest with the `page` fixture — no hand-written browser setup or teardown.
- Use web-first assertions (`expect(...).to_have_text`) that auto-wait, instead of Selenium's explicit waits.
- Write locators that survive a redesign — `get_by_role` / `get_by_test_id` / `get_by_label`.
- Structure page objects as fixtures, not a base-class hierarchy.
- Record tests with `codegen` and debug failures with the trace viewer.
- Port a Playwright-Java test class to Python — the graded exercise.

## Prerequisites

- Module 1 (pytest fixtures, parametrize, markers). The browser tests are built on all of it.
- You've used Playwright in Java or TypeScript (or Selenium) — you know what a locator and a page object are. We won't re-explain them; we translate them.

## Lessons

| # | Lesson | The translation |
|---|---|---|
| 01 | [The page Fixture Replaces Your Browser Setup](https://www.halmurattahir.com/course/python-for-java-sdets/01-the-page-fixture) | `@BeforeMethod` `Playwright.create()/launch()` → the `page` fixture |
| 02 | [Web-First Assertions That Auto-Wait](https://www.halmurattahir.com/course/python-for-java-sdets/02-web-first-assertions) | Selenium explicit waits → `expect(locator).to_have_text(...)` |
| 03 | [Locators That Survive a Redesign](https://www.halmurattahir.com/course/python-for-java-sdets/03-resilient-locators) | brittle CSS/XPath → `get_by_role` / `get_by_test_id` |
| 04 | [Page Objects as Fixtures](https://www.halmurattahir.com/course/python-for-java-sdets/04-page-objects-as-fixtures) | base-class POM → a page object injected by a fixture |
| 05 | [codegen, Trace Viewer & Debugging](https://www.halmurattahir.com/course/python-for-java-sdets/05-codegen-trace-debugging) | manual scripting + breakpoints → `codegen` + the trace viewer |
| 06 | [Capstone: Port a Playwright-Java Test](https://www.halmurattahir.com/course/python-for-java-sdets/06-capstone-port-a-playwright-java-test) | a whole Playwright-Java class → pytest + Playwright Python |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-03-playwright-python/code) — a tiny **Store UI** (`site/index.html`, the Module 1/2 cart/pricing domain as a web page) served on a local ephemeral port and driven by **headless Chromium**. Hermetic, deterministic, verified green (4 passed) on pytest 9.0.3 / pytest-playwright 0.8.0 / Python 3.14. The Playwright-Java "before" lives in [`code/playwright-java-reference/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-03-playwright-python/code/playwright-java-reference).

Get the code:

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-03-playwright-python/code
uv run playwright install chromium   # one-time
uv run pytest -v                      # 4 passed on chromium
```

## Lesson template

Same as Modules 1–2: **The translation** → **You'll be able to** → **The Java reflex** (Playwright-Java) → **The Python way** (from the repo) → **Run it** → **The gotcha** → **Your turn** → **Recap**.
