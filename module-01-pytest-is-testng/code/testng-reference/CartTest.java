// The TestNG "before". This is the Java you already write; tests/test_cart.py is
// the pytest "after". Read them side by side — every construct maps across.
//
// (Illustrative — not wired into a build. It exists so the translation is concrete.)

package store;

import static org.testng.Assert.assertEquals;

import java.util.Map;
import java.util.NoSuchElementException;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;

public class CartTest {

    private Cart cart;                       // ── pytest: no field; `cart` is injected
    private Map<String, Product> catalog;    // ── pytest: no field; `catalog` is injected

    @BeforeMethod                            // ── pytest: the `cart` / `catalog` fixtures
    public void setUp() {
        cart = new Cart();
        catalog = Catalog.sample();
    }

    @Test(groups = "smoke")                  // ── pytest: @pytest.mark.smoke
    public void addIncreasesCounts() {
        cart.add(catalog.get("BOOK"));
        cart.add(catalog.get("BOOK"));
        assertEquals(cart.unitCount(), 2);   // ── pytest: plain `assert cart.unit_count == 2`
        assertEquals(cart.lineCount(), 1);
    }

    @Test(expectedExceptions = NoSuchElementException.class)  // ── pytest: with pytest.raises(...)
    public void removeMissingSkuThrows() {
        cart.remove("MILK");
    }

    @DataProvider(name = "badQty")           // ── pytest: inline @pytest.mark.parametrize
    public Object[][] badQty() {
        return new Object[][] {{0}, {-1}, {-99}};
    }

    @Test(dataProvider = "badQty", expectedExceptions = IllegalArgumentException.class)
    public void addRejectsNonPositiveQty(int badQty) {
        cart.add(catalog.get("PEN"), badQty);
    }
}
