import jakarta.validation.constraints.Positive;

/**
 * Java hands you TWO nets Python seems to "lose": javac (compile-time types) and Bean
 * Validation (runtime value checks). The bonus module recovers both — mypy is the
 * compile-time check, pydantic is the runtime boundary, ruff is the linter/inspections.
 */
public record Money(int cents) {
    public Money {                       // compact constructor — a runtime guard
        if (cents < 0) {
            throw new IllegalArgumentException("Money cannot be negative");
        }
    }
}

// javac checks the field types; @Positive checks the VALUE at runtime — pydantic's Field(gt=0).
record OrderRequest(String sku, @Positive int qty) {}
