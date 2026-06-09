import java.util.ArrayList;
import java.util.List;

public class Cart {
    private final List<LineItem> items = new ArrayList<>();

    // A checked exception in the signature — the compiler forces callers to handle it.
    public void add(Product product, int qty) throws OutOfStockException {
        if (qty > product.getStock()) {
            throw new OutOfStockException(
                product.getSku() + ": asked for " + qty + ", only " + product.getStock() + " in stock");
        }
        items.add(new LineItem(product, qty));
    }
}
