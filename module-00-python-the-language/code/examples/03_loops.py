from store.catalog import CATALOG

for product in CATALOG.values():
    print(product.name)

for i, (sku, product) in enumerate(CATALOG.items()):
    print(i, sku, product.name)

in_stock = [p.sku for p in CATALOG.values() if p.stock > 0]
print("in stock:", in_stock)

bestsellers = [p.name for p in CATALOG.values() if "bestseller" in p.tags]
print("bestsellers:", bestsellers)
