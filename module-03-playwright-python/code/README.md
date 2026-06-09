# Module 3 reference repo — Playwright in Python

The same Playwright engine you know from Java/TypeScript, driven from **pytest**. The
system under test is a tiny self-contained **Store UI** (`site/index.html`) — the
Module 1/2 cart + pricing domain, now a web page — served on an ephemeral local port
and driven by **headless Chromium**. Hermetic: no external site, no network flake.

## Run it

```bash
uv run playwright install chromium    # one-time: download the browser (~90 MB)
uv run pytest -v                       # 4 passed on chromium
```

Verified green on pytest 9.0.3 / pytest-playwright 0.8.0 / Python 3.14, headless
Chromium. The tests are parametrized by browser — note the `[chromium]` in each ID;
add `--browser firefox` to run them on Firefox too.

## Structure

```
code/
├── site/index.html              # the Store UI under test (no build, no framework)
├── tests/
│   ├── conftest.py              # store_url (local-server fixture) + store (page-object fixture)
│   ├── pages/store_page.py      # the StorePage page object — injected, not inherited
│   └── test_store.py            # web-first assertions, parametrize, an error path
└── playwright-java-reference/StoreTest.java   # the Playwright-Java "before"
```

## Why it's hermetic

`tests/conftest.py` starts Python's `http.server` on port 0 (an ephemeral free port),
serves `site/`, and yields the URL. pytest-playwright's `page` fixture gives each test a
fresh, isolated `BrowserContext` — the `@BeforeMethod` browser setup you used to
hand-write, gone. No running server to manage, no shared state between tests.

## Debugging (Lesson 05)

```bash
uv run pytest --headed --slowmo 500              # watch it run
uv run pytest --tracing retain-on-failure        # capture a trace on failures
uv run playwright show-trace test-results/.../trace.zip
uv run python -m http.server 8000 --directory site   # second terminal — the suite's server only lives during a pytest run
uv run playwright codegen http://127.0.0.1:8000      # record clicks into Python
```
