roll = 0
count = 0
import random

while roll != 6:
    roll = random.randint(1,6)
    print("Rolling dice : ",roll)
    count += 1

print("Total attempts: ",count)