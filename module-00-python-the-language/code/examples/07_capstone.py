from store.money import Money

price = Money.of(19.99)
print("price:", price, "| repr:", repr(price))
print("doubled:", price + price)
try:
    Money(-100)
except ValueError as exc:
    print("rejected:", exc)
