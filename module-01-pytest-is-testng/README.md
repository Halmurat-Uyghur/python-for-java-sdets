# Module 1 — pytest Is TestNG, Translated

> You don't need to "learn pytest." You need to translate TestNG. This module maps your entire TestNG mental model onto pytest in an afternoon — and shows you the one genuinely new idea (dependency-injected fixtures) that will make you resent `@BeforeMethod` inheritance.

## What you'll own by the end

- Write and run pytest tests without reaching for `assertEquals` or a base class.
- Map every TestNG lifecycle annotation to its pytest fixture, and know when the mapping lies.
- Replace `@DataProvider` with `parametrize` — including the runtime/dynamic case most people miss.
- Reproduce TestNG groups + `testng.xml` suite selection with markers and config.
- Lay out `conftest.py` files so a multi-package suite stays clean instead of becoming "the fixture jungle."
- Port a real TestNG test class to idiomatic pytest — the graded exercise.

## Prerequisites

- You can run `uv run pytest` (Module 0, or the 90-second version in Lesson 00).
- You've written TestNG tests in anger. We assume `@BeforeMethod`, `@DataProvider`, `@Test(groups=)`, and `testng.xml` are muscle memory.

## Lessons

| # | Lesson | The translation |
|---|---|---|
| 00 | [Setup in 90 seconds](https://www.halmurattahir.com/course/python-for-java-sdets/00-setup) | get the reference repo green so you can follow along |
| 01 | [Your first test & the assertion that needs no library](https://www.halmurattahir.com/course/python-for-java-sdets/01-first-test-and-assertions) | `assertThat`/Hamcrest → plain `assert` (rewritten) |
| 02 | [Fixtures are `@BeforeMethod`, injected by name](https://www.halmurattahir.com/course/python-for-java-sdets/02-fixtures-are-injected-setup) | `@BeforeMethod`/`@BeforeClass` + base class → fixtures + `conftest.py` |
| 03 | [`parametrize` is `@DataProvider` (with less ceremony)](https://www.halmurattahir.com/course/python-for-java-sdets/03-parametrize-is-dataprovider) | `@DataProvider` → `@pytest.mark.parametrize` (+ the dynamic case) |
| 04 | [Markers, selection & suite config](https://www.halmurattahir.com/course/python-for-java-sdets/04-markers-selection-suite-config) | `@Test(groups=)` + `testng.xml` → markers + `-m`/`-k`/nodeid + config |
| 05 | [conftest layering & the plugin toolbelt](https://www.halmurattahir.com/course/python-for-java-sdets/05-conftest-layering-and-plugins) | fixture discovery rules; Mockito/JaCoCo → `pytest-mock`/`pytest-cov` |
| 06 | [Capstone: port a TestNG class to pytest](https://www.halmurattahir.com/course/python-for-java-sdets/06-capstone-port-a-testng-class) | the graded translation exercise |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-01-pytest-is-testng/code) — a tiny shopping-cart + pricing domain (pure Python, runs in 0.02s). The matching TestNG originals live in [`code/testng-reference/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-01-pytest-is-testng/code/testng-reference) so every translation is concrete: read the `.java` "before" next to the pytest "after."

Get the code:

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-01-pytest-is-testng/code
uv run pytest -v        # 10 tests, green
```

## Lesson template (so every lesson reads the same)

Each lesson follows: **The translation** (one line) → **You'll be able to** → **The Java reflex** → **The Python way** (with code from the repo) → **Run it** → **The gotcha** (a Java-dev-specific trap) → **Your turn** (exercise) → **Recap** (the one line to remember).
