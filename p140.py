marks = [78,97,83,89,71,94]

subjects = ['Maths','Social',"Science",'Telugu','Hindi','English']
Score = 0
results = {}
for i in range(len(marks)):
  results[subjects[i]] = marks[i]
Score = sum(marks)/ len(marks)
print(round(Score,2))
print(f"{Score:.2f}")