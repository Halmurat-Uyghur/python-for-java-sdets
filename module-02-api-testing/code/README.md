# Module 2 reference repo — API Testing Without REST Assured

A tiny **Store API** (FastAPI) is the system under test. You drive it with **httpx**
and validate responses with **pydantic** — the modern Python replacement for the
REST Assured `given().when().then()` chain you know from Java.

## Run it

```bash
uv run pytest -v        # 9 passed — the httpx + pydantic suite, fully hermetic
```

The suite never opens a socket: `TestClient` (a subclass of `httpx.Client`) drives the
FastAPI app **in-process**. Swap one line in `tests/conftest.py` —
`httpx.Client(base_url="https://staging.example.com")` — and the same tests run
black-box against a deployed service.

## Structure

```
code/
├── src/store_api/
│   ├── app.py            # the Store API: GET /products, GET /products/{sku}, POST /checkout
│   └── models.py         # the API's own pydantic request/response models
├── tests/
│   ├── conftest.py       # the `client` fixture (your reusable RequestSpecification)
│   ├── contracts.py      # the response schemas YOUR TESTS own (black-box contracts)
│   ├── test_products.py  # GET: status, body schema, 404
│   └── test_checkout.py  # POST: parametrized promos + the two 422 validation paths
└── restassured-reference/StoreApiTest.java   # the given/when/then "before"
```

## Contract & fuzz testing (Lesson 04)

Schemathesis reads the app's auto-generated OpenAPI and property-fuzzes it — no deps
in this repo, run it on demand:

```bash
uv run --with schemathesis pytest contract/   # generates cases from /openapi.json
```

Heads up: it will surface findings (e.g. the API returns an **undocumented 422** on
schema-valid input). That's the point — contract testing catches spec drift your
hand-written tests can't. Lesson 04 walks through reading the finding and closing it.

## A currency note (httpx → httpx2)

Running the suite prints a `StarletteDeprecationWarning: install httpx2 instead`. In
2026 httpx is transitioning to **httpx2** (now under Pydantic stewardship). It's
non-fatal — httpx still works — and we stay on httpx for this module because it's the
stable, widely-deployed choice. Lesson 01 covers the transition.
