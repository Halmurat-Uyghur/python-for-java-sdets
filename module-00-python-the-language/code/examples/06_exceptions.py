from store.cart import Cart
from store.catalog import CATALOG
from store.errors import OutOfStockError

cart = Cart()
try:
    cart.add(CATALOG["MUG"], qty=1)   # MUG has stock=0
except OutOfStockError as exc:
    print("caught:", exc)


def find_name(sku: str) -> str:
    product = CATALOG.get(sku)        # .get returns None on a miss
    return product.name               # AttributeError when product is None


try:
    find_name("NOPE")
except AttributeError as exc:
    print("NoneType bug:", exc)
