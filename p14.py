import time
start = int(input("Start the Exam:"))
s = start
for i in range(s,0,-1):
    if i == 3:
        print("You are running out of time hurry up")
    print(i)
    time.sleep(2)
print("times up")
