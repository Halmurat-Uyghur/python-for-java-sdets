from store.cart import Cart
from store.catalog import CATALOG

cart = Cart()
cart.add(CATALOG["BOOK"])          # qty defaults to 1
cart.add(CATALOG["PEN"], qty=3)    # keyword argument
print("line items:", len(cart.items))
print("total:", cart.total())


def describe(*tags, **counts):
    return f"tags={tags} counts={counts}"


print(describe("books", "stationery", book=1, pen=3))
