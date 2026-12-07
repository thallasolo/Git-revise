import time
import winsound

start = int(input("Enter the time in seconds: "))

if start <= 0:
    print("Invalid number, check again")
else:
    for i in range(start, 0, -1):
        minutes = i // 60
        seconds = i % 60
        print(f"{minutes:02d}:{seconds:02d}", end="\r")

        if i == 10 or i == 5:
            print()

        if i == 10:
            print("10 seconds left")
        elif i == 5:
            print("Hurry up!")

        time.sleep(1)

print("\nTime's up!")

# Simple beep alarm
winsound.Beep(1000, 500)  # frequency 1000 Hz, duration 500 ms
winsound.Beep(1000, 500)
winsound.Beep(1000, 500)