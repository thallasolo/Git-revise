import time 
import winsound

hours = int(input("Emter the no of hours: "))
minutes = int(input("Enter the no of  minutes: "))
seconds = int(input("Enter the no of seconds: "))

start = hours * 3600 + minutes * 60 +seconds

for i in range(start,0,-1):
    Hours = i // 3600
    Minutes = (i % 3600)// 60
    Seconds = i % 60

    print(f"{Hours:02d}:{Minutes:02d}:{Seconds:02d}", end="\r")

    if i == 10:
        print("Only 10 seconds left")
    if i == 5:
        print("Hurry up")

    time.sleep(1)
print("Times up")

winsound.Beep(1000,500)
winsound.Beep(1000,500)

