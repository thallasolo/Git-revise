words = ["apple", "banana", "apple", "mango", "apple", "banana"]
fruits = {}
for word in words:
    if word in fruits:
        fruits[word] += 1
    else:
        fruits[word] = 1

print(fruits)