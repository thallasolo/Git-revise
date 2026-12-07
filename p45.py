import time
import winsound

print("\n Count down timer \n")

hours = int(input("Enter Hours: "))
Minutes = int(input("Enter Minutes: "))
Seconds = int(input("Enter Seconds: "))

start = hours * 3600 + Minutes * 60 + Seconds

for i in range(start, 0, -1):
    Hours = i // 3600
    Minutes = (i % 3600) // 60
    seconds = i % 60
    print(f"{Hours:02d}:{Minutes:02d}:{seconds:02d}")
    time.sleep(1)

    if i == 10:
        print("Time is running up")

print("times up")
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)
