# Module 0 — Python the Language, for Java SDETs

> The on-ramp the rest of the course assumes — Python the language, mapped from Java, before you touch pytest.

## Who this is for

A Java SDET who can already write tests in anger, but for whom the Python *language* is still friction — every loop, collection, and class makes you stop and translate. This module makes the syntax stop being in the way. We map Python onto the Java you already know, construct by construct, so by Module 1 you're thinking about tests, not about what a comprehension is.

## Lessons

| # | Lesson | The Java → Python translation |
|---|---|---|
| 00 | [Python & uv setup in 90 seconds](https://www.halmurattahir.com/course/python-for-java-sdets/00-python-and-uv-setup) | clone the repo + install uv; `javac`/`java` → `uv run python`; no `public static void main`, no semicolons, indentation = blocks |
| 01 | [Variables, strings & None](https://www.halmurattahir.com/course/python-for-java-sdets/01-variables-strings-and-none) | `int x = 5;` → `x = 5`; `String.format`/`+` → f-strings; `null` → `None` |
| 02 | [The four collections](https://www.halmurattahir.com/course/python-for-java-sdets/02-the-four-collections) | `List`/`Map`/`Set` → `list`/`dict`/`set` — plus `tuple`, which Java has no word for |
| 03 | [Loops & comprehensions](https://www.halmurattahir.com/course/python-for-java-sdets/03-loops-and-comprehensions) | `for (T x : xs)` → `for x in xs`; Streams `.filter().map().collect()` → comprehensions |
| 04 | [Functions & kwargs](https://www.halmurattahir.com/course/python-for-java-sdets/04-functions-and-kwargs) | `def`; positional/keyword/default args, `*args`/`**kwargs`; no method overloading |
| 05 | [Classes & @dataclass](https://www.halmurattahir.com/course/python-for-java-sdets/05-classes-and-objects) | constructor+`this` → `__init__`+`self`, no `new`; POJO/`record` → `@dataclass` |
| 06 | [Exceptions, None & type hints](https://www.halmurattahir.com/course/python-for-java-sdets/06-exceptions-none-and-type-hints) | `try/catch` → `try/except`; no checked exceptions; hints + mypy = your compiler back |
| 07 | [Capstone: port a Java class](https://www.halmurattahir.com/course/python-for-java-sdets/07-capstone-port-a-java-class) | port the complete `Money.java` to idiomatic Python — the graded exercise |

## How the module is built

Every lesson is taught against three things that live side by side:

- **`README.md`** (this file) — the curriculum and lesson map.
- **The lessons** — one per row above, hosted on the site (the links in the table). Each follows the same rhythm: the one-line translation → what you'll be able to do → **the Java reflex** → **the Python way** → run it → the gotcha (a Java-dev-specific trap) → your turn → recap.
- **[`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-00-python-the-language/code)** — the runnable reference repo. A tiny `store` domain (`money`, `catalog`, `cart`) built with *pure* language features, no third-party deps. Inside it, **`code/java-reference/`** holds the Java "before" each translation maps from — read the `.java` source next to the Python it becomes, so every mapping is concrete instead of hand-waved. **`code/examples/`** holds one runnable script per lesson.

This is the same `store` domain the later modules test. The code you write learning the language here in Module 0 is the code you'll point pytest at in Module 1.

## Get the code

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-00-python-the-language/code
```

## Running any example

Every lesson quotes real stdout from a script in `code/examples/`. From the `code/` directory above:

```bash
uv run python examples/03_loops.py
```

`uv` resolves a `.venv` and runs the script — no `activate` step, no manual `pip install`.

Note that everything in Module 0 runs with **`python`, not `pytest`**. That's deliberate: this module is pre-pytest by design. pytest starts in Module 1, where these same scripts become a test suite.
