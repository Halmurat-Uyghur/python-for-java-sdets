import java.util.function.Function;

public class Functions {
    // Two overloads — Java's way to express an optional quantity:
    static int add(String sku) {
        return add(sku, 1);
    }

    static int add(String sku, int qty) {
        return qty;
    }

    public static void main(String[] args) {
        add("BOOK");            // qty defaults via the overload
        add("PEN", 3);

        Function<Integer, Integer> doubler = n -> n * 2;
        System.out.println(doubler.apply(21));
    }
}
