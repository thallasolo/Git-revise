import time
import pygame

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

# Play alarm sound
pygame.mixer.init()
sound = pygame.mixer.Sound("alarm.wav")  # put a .wav file in the same folder
sound.play()
time.sleep(sound.get_length())  # wait until it finishes