# Module 2 — API Testing Without REST Assured

> The top Stack Overflow answer for "REST Assured equivalent in Python" still points to a tool last touched in 2020. Ignore it. The 2026 senior stack is **httpx** (the request), **pydantic** (typed response validation), and **schemathesis** (contract/fuzz testing the Java stack has no equivalent for). This module maps your REST Assured muscle memory onto it.

## What you'll own by the end

- Drive any API with httpx and a reusable `Client` fixture — your `RequestSpecification`, as dependency injection.
- Validate response bodies against a **pydantic model** you own, instead of poking at JSON keys.
- Test status codes and error paths (200 / 404 / 422) with parametrized cases.
- Auto-generate contract/fuzz tests from an OpenAPI schema with schemathesis — and read what it finds.
- Mock outbound httpx calls with respx so your tests never depend on a third party.
- Port a REST Assured test class to httpx + pydantic — the graded exercise.

## Prerequisites

- Module 1 (pytest fixtures, parametrize, markers). The API tests reuse all of it.
- You've written REST Assured tests: `given().when().then()`, `body(...)` matchers, `statusCode(...)` are muscle memory.

## Lessons

| # | Lesson | The translation |
|---|---|---|
| 01 | [httpx Is Your REST Client](https://www.halmurattahir.com/course/python-for-java-sdets/01-httpx-is-your-rest-client) | `given().when().then()` → httpx `Client` + plain asserts |
| 02 | [Validate the Body With pydantic, Not Key-Poking](https://www.halmurattahir.com/course/python-for-java-sdets/02-validate-the-body-with-pydantic) | Hamcrest `body(...)` matchers → `Model.model_validate_json` |
| 03 | [Status Codes & Error Paths](https://www.halmurattahir.com/course/python-for-java-sdets/03-status-codes-and-error-paths) | `statusCode(404)` + `@DataProvider` → parametrized status/422 tests |
| 04 | [Contract & Fuzz Testing With schemathesis](https://www.halmurattahir.com/course/python-for-java-sdets/04-contract-testing-with-schemathesis) | (no Java-stack equivalent) → OpenAPI-driven property tests |
| 05 | [Mock Outbound Calls With respx](https://www.halmurattahir.com/course/python-for-java-sdets/05-mocking-with-respx) | WireMock → respx (mock the httpx transport) |
| 06 | [Capstone: Port a REST Assured Suite](https://www.halmurattahir.com/course/python-for-java-sdets/06-capstone-port-the-rest-assured-suite) | a whole REST Assured class → httpx + pydantic |

## The reference repo

Everything is taught against [`code/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-02-api-testing/code) — a tiny **Store API** (FastAPI: `GET /products`, `GET /products/{sku}`, `POST /checkout`) that's the Module 1 cart/pricing domain, now over HTTP. The suite is **hermetic** (httpx drives the app in-process, no server, no network) and verified green on pytest 9.0.3 / Python 3.14. The REST Assured "before" lives in [`code/restassured-reference/`](https://github.com/Halmurat-Uyghur/python-for-java-sdets/tree/main/module-02-api-testing/code/restassured-reference).

**Get the code:**

```bash
git clone https://github.com/Halmurat-Uyghur/python-for-java-sdets.git   # skip if already cloned
cd python-for-java-sdets/module-02-api-testing/code
uv run pytest -v        # 9 passed
```

## Lesson template

Same as Module 1: **The translation** → **You'll be able to** → **The Java reflex** (REST Assured) → **The Python way** (httpx/pydantic from the repo) → **Run it** → **The gotcha** → **Your turn** → **Recap**.
