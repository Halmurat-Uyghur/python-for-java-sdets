"""Contract / fuzz tests — run on demand (schemathesis is NOT a repo dependency):

    uv run --with schemathesis pytest contract/ -q

This run is INTENTIONALLY RED, and that is the deliverable. schemathesis reads the
app's auto-generated /openapi.json, generates schema-valid requests for every route,
and finds that the API rejects some of them with an UNDOCUMENTED 422
(check: RejectedPositiveData). That finding is the whole point of contract testing —
see Lesson 04 for how to read it and the two honest ways to close the gap.

It lives outside tests/ so the normal `uv run pytest` (testpaths = ["tests"]) stays
green; only an explicit `pytest contract/` runs it.
"""

import schemathesis

from store_api.app import app

schema = schemathesis.openapi.from_asgi("/openapi.json", app)


@schema.parametrize()
def test_api_contract(case):
    case.call_and_validate()  # generate, send, validate the response against the spec
