import time
import winsound

Minutes = int(input("Enter Minutes:"))
seconds = int(input("enter seconds: "))
start = Minutes * 60 + seconds
for i in range(start,0,-1):

    minutes = i // 60
    seconds = i % 60

    print(f"{minutes:02d}:{seconds:02d}",end="\r")
    time.sleep(1)
print("\n Break time")
winsound.Beep(1500,1000)

import winsound

# Option 1: simple beep
winsound.Beep(1000, 500)

# Option 2: system exclamation sound
winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)

# Option 3: non-blocking system sound
winsound.PlaySound("SystemExit", winsound.SND_ALIAS | winsound.SND_ASYNC)
