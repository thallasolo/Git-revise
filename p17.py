for i in range(5, 0, -1):
    print(f"{i:02d}", end="\r")
    import time
    time.sleep(1)
print()  # move to next line after loop