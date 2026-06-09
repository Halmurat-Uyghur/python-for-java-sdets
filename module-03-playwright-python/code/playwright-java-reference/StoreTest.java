// The Playwright-Java "before". This is the SAME Playwright API you know — locators,
// auto-waiting, web-first assertions — just hosted in Java. tests/test_store.py is the
// "after". The translation is almost mechanical; the real new idea is that the browser
// setup (@BeforeMethod below) becomes a pytest FIXTURE you never write.
//
// (Illustrative — not wired into a build.)

package store;

import static com.microsoft.playwright.assertions.PlaywrightAssertions.assertThat;

import com.microsoft.playwright.*;
import org.testng.annotations.*;

public class StoreTest {

    Playwright playwright;       // ── pytest-playwright: gone — the `page` fixture
    Browser browser;            //     gives you an isolated page per test for free
    Page page;
    String baseUrl;

    @BeforeMethod
    void setUp() {
        playwright = Playwright.create();
        browser = playwright.chromium().launch();
        page = browser.newContext().newPage();
        // baseUrl = ... your test server
    }

    @AfterMethod
    void tearDown() {
        browser.close();
        playwright.close();
    }

    @Test
    void addUpdatesCartCount() {
        page.navigate(baseUrl);                          // ── page.goto(store_url) (in the fixture)
        page.getByTestId("add-BOOK").click();            // ── store.add("BOOK")
        page.getByTestId("add-BOOK").click();
        assertThat(page.getByTestId("cart-count")).hasText("2");  // ── expect(...).to_have_text("2")
    }

    @Test
    void unknownPromoShowsError() {
        page.navigate(baseUrl);
        page.getByTestId("add-PEN").click();
        page.getByTestId("promo").fill("BOGUS");         // ── store.promo_input.fill("BOGUS")
        page.getByTestId("checkout").click();
        assertThat(page.getByTestId("promo-error")).isVisible();  // ── expect(...).to_be_visible()
    }
}
