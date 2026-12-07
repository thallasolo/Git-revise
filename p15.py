import time

start = int(input("Enter exam time in seconds: "))

if start <= 0:
    print("Invalid time. Please enter a positive number of seconds.")
else:
    for i in range(start, 0, -1):
        minutes = i // 60
        seconds = i % 60
        print(f"{minutes:02d}:{seconds:02d}", end="\r")
        
        if i == 10 or i == 3:
            print()  # move to new line for warning
            if i == 10:
                print("⚠️  10 seconds left!")
            elif i == 3:
                print("⚠️  3 seconds left! Hurry up!")
        
        time.sleep(1)
    
    print()
    print("⏰ Time's up!")