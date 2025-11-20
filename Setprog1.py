a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

union_set = a | b
intersection_set = a & b
difference_set = a - b
symmetric_diff_set = a ^ b

print("Set a", a)
print("Set b", b)
print("\nUnion (a U b):", union_set)
print("Intersection (A   B)", intersection_set)
print("Difference (a - b)", difference_set)
print("Symmetric difference (a ^ b)", symmetric_diff_set)