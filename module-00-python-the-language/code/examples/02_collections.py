from store.catalog import CATALOG

skus = list(CATALOG.keys())
print("skus (list):", skus)
print("book tags (set):", CATALOG["BOOK"].tags)
point = (1, 2)
print("point (tuple):", point, "| x =", point[0])
print("slice skus[:2]:", skus[:2])
