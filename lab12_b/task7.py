# Create two lists
a = [2023, "setu", "Carlow"]
b = ["kilkenny road", "Co Carlow"]

# 1. Add elements of list b to list a
a.extend(b)
print("After extend:", a)

# 2. Insert "R93 V960" in the 2nd position
a.insert(1, "R93 V960")
print("After insert:", a)

# 3. Remove the last item
a.pop()
print("After pop:", a)

# 4. Find the index of "setu"
print("Index of setu:", a.index("setu"))

# 5. Count how many times "setu" appears
print("Count of setu:", a.count("setu"))

# 6. Create a copy of list a
c = a.copy()
print("Copy of list a:", c)
