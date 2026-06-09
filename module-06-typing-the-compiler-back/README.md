# Bonus — What You Lose and How to Get It Back

> The sharpest objection a Java SDET has about Python: *"I lose static typing — javac and my IDE catch the bad call before it ships. Python won't."* That's half right, and worth conceding cleanly: you **do** lose javac's automatic compile-time *guarantee* — nothing stops a wrong-typed call from reaching runtime by default. But you recover the **net**. Type hints give you the signatures, `mypy --strict` puts the compile-time check back in your editor and CI, **pydantic** adds a runtime boundary check static types never gave you, and **ruff** is your warnings and inspections. Gate all four in CI and "the build fails on a type error" is true again.

## What you'll own by the end

- **Type hints as signatures** — `def find_price(sku: str) -> int | None` reads like a Java method signature and documents intent the same way.
- **`mypy --strict` as the compile-time check** — javac moved left, into your editor and your pipeline, catching the str-for-int and the `None` deref before runtime.
- **pydantic as the runtime boundary** — validate untrusted JSON at the edge and reject bad input with a typed error, the check javac alone never did.
- **ruff as the warnings/inspections** — the unused import, the `== None`, the mutable default argument, flagged and autofixed (Checkstyle + SpotBugs, in one fast tool).
- **A CI + pre-commit gate** that fails the build on a type error, so the guarantee you "lost" is back where it belongs — in the pipeline.

## Prerequisites

The rest of the course. You have already seen type hints, `None`, and the mutable-default-argument bug in Modules 0–5 — this module wires them into a real safety net.

## Lessons

| # | Lesson | The Java → Python translation |
|---|---|---|
| 01 | [Type Hints Are Signatures](https://www.halmurattahir.com/course/python-for-java-sdets/01-type-hints-are-signatures) | a method signature → `def f(x: int) -> str` |
| 02 | [mypy --strict Is Your Compiler](https://www.halmurattahir.com/course/python-for-java-sdets/02-mypy-is-your-compiler) | javac → `mypy --strict`, moved to the editor and CI |
| 03 | [pydantic Is the Boundary](https://www.halmurattahir.com/course/python-for-java-sdets/03-pydantic-is-the-boundary) | Bean Validation → pydantic, the runtime boundary check |
| 04 | [ruff Is Your Warnings](https://www.halmurattahir.com/course/python-for-java-sdets/04-ruff-is-your-warnings) | Checkstyle / SpotBugs warnings → ruff + `--fix` autofix |
| 05 | [Capstone: Gate It in CI](https://www.halmurattahir.com/course/python-for-java-sdets/05-capstone-gate-it-in-ci) | the build fails on a type error again → pre-commit + CI |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-06-typing-the-compiler-back/code), a tiny typed **Store** domain that recovers javac's net in Python:

- [`src/store/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-06-typing-the-compiler-back/code/src/store) — the clean, fully typed domain (`money.py`, `orders.py`, `models.py`), **mypy-strict and ruff clean**.
- [`examples/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-06-typing-the-compiler-back/code/examples) — the deliberately broken demos, run explicitly to watch the tools catch them (`mypy_catches_this.py`, `pydantic_boundary.py`, `ruff_before.py`).
- [`.pre-commit-config.yaml`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-06-typing-the-compiler-back/code/.pre-commit-config.yaml) + [`.github/workflows/typecheck.yml`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-06-typing-the-compiler-back/code/.github/workflows/typecheck.yml) — the gate (capstone): `ruff check src` then `mypy --strict src` (the workflow is reference-only — not at the repo root, it won't run here).
- [`java-reference/Money.java`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/blob/main/module-06-typing-the-compiler-back/code/java-reference/Money.java) — the javac + Bean Validation "before".

**Get the code:**

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git
cd python-for-java-sdets/module-06-typing-the-compiler-back/code
```

```bash
uv run mypy --strict src                       # the type gate — clean
uv run ruff check src                          # the warnings gate — clean
uv run mypy examples/mypy_catches_this.py      # watch mypy flag a str-for-int and a None deref
uv run python examples/pydantic_boundary.py    # pydantic parses good JSON, rejects bad
uv run ruff check examples/ruff_before.py      # unused import, mutable default, == None
```

---

This is the optional bonus that closes the course — the credibility module. By the end you can answer the typing objection honestly: concede the guarantee, then show the net you put back in its place.
