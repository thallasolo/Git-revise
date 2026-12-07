import time
import winsound
print("\n Countdown timer \n")
hours  = int(input("Enter hours: "))
min = int(input("Enter Minutes: "))
sec = int(input("Enter seconds: "))

start_timer = hours * 3600 + min * 60 + sec
for i in range(start_timer,0,-1):
    Hours = i // 3600
    Minutes = i % 3600 // 60
    Seconds = i %  60

    print(f"{Hours:02d}:{Minutes:02d}:{Seconds:02d}",end="\r")
    time.sleep(1)
print("Times up!!! ")
winsound.Beep(1000,500)