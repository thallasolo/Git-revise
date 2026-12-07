marks = {"ram": 85, "shyam": 72, "hari": 91, "ravi": 64, "arjun": 78}
for mark in marks:
    print(mark,marks[mark])

Average = {}
topper = None
highest_score = 0
for mark in marks:
    if marks[mark] > highest_score:
        highest_score = marks[mark]
        topper = mark
    if marks[mark] >= 80:
        Average[mark] = marks[mark]
        
print(topper,highest_score)
print(Average)
