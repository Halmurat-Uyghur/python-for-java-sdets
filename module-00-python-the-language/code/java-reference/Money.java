import java.util.Objects;

/** The POJO the Module 0 capstone ports to a single Python @dataclass. */
public final class Money {
    private final int cents;

    public Money(int cents) {
        if (cents < 0) {
            throw new IllegalArgumentException("Money cannot be negative: " + cents + " cents");
        }
        this.cents = cents;
    }

    public static Money of(double dollars) {
        return new Money((int) Math.round(dollars * 100));
    }

    public int getCents() {
        return cents;
    }

    public Money plus(Money other) {
        return new Money(this.cents + other.cents);
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Money)) return false;
        return cents == ((Money) o).cents;
    }

    @Override
    public int hashCode() {
        return Objects.hash(cents);
    }

    @Override
    public String toString() {
        return String.format("$%.2f", cents / 100.0);
    }
}
