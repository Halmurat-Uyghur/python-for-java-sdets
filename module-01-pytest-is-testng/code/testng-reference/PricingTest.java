// The TestNG "before" for data-driven pricing tests. Compare with
// tests/pricing/test_pricing.py — the Object[][] table becomes one decorator.
//
// (Illustrative — not wired into a build.)

package store;

import static org.testng.Assert.assertEquals;

import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;

public class PricingTest {

    @DataProvider(name = "promos")           // ── pytest: @pytest.mark.parametrize(...)
    public Object[][] promos() {
        return new Object[][] {
            { null,        10_000 },
            { "WELCOME10",  9_000 },
            { "VIP25",      7_500 },
        };
    }

    @Test(dataProvider = "promos")
    public void applyPromo(String code, int expectedCents) {
        assertEquals(Pricing.applyPromo(10_000, code), expectedCents);
    }

    @Test(expectedExceptions = InvalidPromoException.class)  // ── pytest: with pytest.raises(...)
    public void unknownPromoThrows() {
        Pricing.applyPromo(10_000, "BOGUS");
    }
}
