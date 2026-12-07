import time
import winsound

h = int(input("Enter hours: "))
m = int(input("enter minutes:"))
s = int(input("Enter seconds: "))

s = h * 3600 + m * 60 + s

for i in range(s,0,-1):
    hours = i // 3600
    minutes = i % 3600 // 60
    seconds = i % 60

    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}",end="\r")
    if i == 10:
     print("Hurry up")

    time.sleep(1)
    print(" times up")

winsound.Beep(1000,500)
winsound.Beep(1000,500)
winsound.Beep(2000,1000)