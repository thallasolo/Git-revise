amout = 1289
note_100 = amout // 100
amout = amout % 100
note_50 = amout // 50
amout = amout % 50
note_20 = amout // 20
amout = amout % 20
note_10=  amout // 10
amout = amout % 10
rupee_5 = amout // 5
amout = amout % 5
rupee_2 = amout // 2
amout = amout % 2
rupee_1 = amout // 1
remaining_amount = amout % 1

print("no of 100 notes:",note_100)
print("no of 50 notes: ",note_50)
print("no of 20 notes:",note_20)
print("no of 10 notes: ",note_10)
print("no of 5 coins:",rupee_5)
print("no of 2 coins:",rupee_2)
print("no of remaining coins:",remaining_amount)
