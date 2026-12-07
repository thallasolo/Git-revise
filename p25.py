import time
import winsound
h = int(input("hours: "))
m  = int(input("minutes: "))
s = int(input("seconds: "))


start = h * 3600 + m * 60 + s
for i in range(start,0,-1):
    hours = i// 3600
    minutes = i % 3600 // 60
    seconds = i % 60
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}",end="\r")
    if i == 10:
        print("hurry up")

    time.sleep(1)
print("times up")
winsound.Beep(1000,500)
winsound.Beep(1000,500)