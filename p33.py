rupees = 987

notes_100 = rupees // 100
rupees = rupees % 100

notes_50 = rupees // 50    # fixed here
rupees = rupees % 50

notes_20 = rupees // 20
rupees = rupees % 20

notes_10 = rupees // 10
rupees = rupees % 10

note_5 = rupees // 5
remaining = rupees % 5

print("100 rupee notes:", notes_100)
print("50 rupee notes:", notes_50)
print("20 rupee notes:", notes_20)
print("10 rupee notes:", notes_10)
print("5 rupee notes:", note_5)
print("Remaining:", remaining)