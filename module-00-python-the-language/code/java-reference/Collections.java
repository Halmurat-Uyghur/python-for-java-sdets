import java.util.*;
import java.util.stream.*;

public class Collections {
    public static void main(String[] args) {
        List<String> skus = new ArrayList<>(List.of("BOOK", "PEN", "MUG"));
        Map<String, Integer> stock = new HashMap<>();
        stock.put("BOOK", 5);
        stock.put("PEN", 200);
        stock.put("MUG", 0);
        Set<String> tags = new HashSet<>(Set.of("books", "bestseller"));

        // The stream pipeline you reach for:
        List<String> inStock = skus.stream()
            .filter(sku -> stock.getOrDefault(sku, 0) > 0)
            .collect(Collectors.toList());
        System.out.println(inStock);
        System.out.println(tags);
    }
}
