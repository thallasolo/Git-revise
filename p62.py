import time
for i in range(10,0,-1):
    print(f"{i:02d}",end="\r")
    if i == 5:
        print("Half Point Reached")
    time.sleep(1)
print("\n times up!!!\n ")