// The REST Assured "before". This is the given/when/then DSL you know; the pytest
// files (tests/test_products.py, tests/test_checkout.py) are the "after".
//
// The translation: REST Assured bundles request-building + assertions into one fluent
// chain. In Python that splits cleanly into httpx (the request) + pydantic/plain asserts
// (the validation). You lose the chain; you gain typed, reusable response contracts.
//
// (Illustrative — not wired into a build.)

package store;

import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.equalTo;

import org.testng.annotations.Test;

public class StoreApiTest {

    @Test
    public void getProductReturnsExpectedFields() {
        given()
            .baseUri("http://localhost:8000")          // ── pytest: the `client` fixture
        .when()
            .get("/products/BOOK")
        .then()
            .statusCode(200)                            // ── assert resp.status_code == 200
            .body("name", equalTo("The Pragmatic Programmer"))  // ── ProductOut.model_validate_json(...)
            .body("price_cents", equalTo(3500));
    }

    @Test
    public void unknownProductReturns404() {
        given()
            .baseUri("http://localhost:8000")
        .when()
            .get("/products/NOPE")
        .then()
            .statusCode(404);                           // ── assert resp.status_code == 404
    }

    @Test
    public void checkoutWithBadPromoReturns422() {
        given()
            .baseUri("http://localhost:8000")
            .contentType("application/json")
            .body("{\"items\":[{\"sku\":\"PEN\",\"qty\":1}],\"promo\":\"BOGUS\"}")
        .when()
            .post("/checkout")
        .then()
            .statusCode(422);                           // ── with the JSON body sent via httpx json=
    }
}
