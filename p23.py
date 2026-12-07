import time
import winsound

h = int(input("Enter hours: "))
m = int(input("Enter Minutes: "))
s = int(input("Enter minutes: "))

start = h * 3600 + m * 60 + s

for i in range(start , 0,-1):
    Hours = i // 3600
    Minutes = i % 3600 // 60
    Seconds = i %  60

    print(f"{Hours:02d}:{Minutes:02d}:{Seconds:02d}", end= "\r")

    if i == 10:
        print("Hurry up mate")
    time.sleep(1)
print("\n times up")

winsound.Beep(1200,500)
winsound.Beep(1500,750)
