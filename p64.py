original = [3, 1, 2]
working = original.copy()

working.sort()
print(original)  # [3, 1, 2]  ← safe
print(working)   # [1, 2, 3]