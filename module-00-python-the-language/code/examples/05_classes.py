from store.money import Money

a = Money.of(39.99)
b = Money.of(2.50)
print("repr:", repr(a))
print("a + b:", a + b)
print("a == Money(3999):", a == Money(3999))
print("b < a:", b < a)
print("str:", str(a))
