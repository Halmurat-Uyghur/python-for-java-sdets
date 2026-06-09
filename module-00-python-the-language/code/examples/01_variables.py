name = "Ada"
visits = 5
print(f"{name} has {visits} visits")

last_login = None
print(f"last_login is None: {last_login is None}")

for value in ["", "x", 0, 42, [], [1]]:
    print(f"bool({value!r}) = {bool(value)}")
