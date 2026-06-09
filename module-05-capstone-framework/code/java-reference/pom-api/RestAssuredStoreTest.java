import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.equalTo;

import io.restassured.http.ContentType;
import org.testng.annotations.Test;

/**
 * The API "before" — a REST Assured suite that historically lived in its OWN Maven
 * module (pom-api), separate from the UI tests. It assumes the app is already running
 * somewhere (hardcoded host), because the API module can't easily share a live server
 * with the UI module. That seam is what the Python capstone collapses into one repo.
 */
public class RestAssuredStoreTest {
    @Test
    public void checkoutTotal() {
        given()
            .contentType(ContentType.JSON)
            .body("{\"items\":[{\"sku\":\"BOOK\",\"qty\":2}]}")
        .when()
            .post("http://localhost:8080/api/checkout")
        .then()
            .statusCode(200)
            .body("total_cents", equalTo(7998));
    }
}
