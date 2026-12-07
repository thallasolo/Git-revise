def vowel_count():
    count = 0
    word = input("Enter the word: ")
    for letter in word:
        if letter in "aeiou":
            count += 1
    return count
print(vowel_count())


def vowel_count(word):
    count = 0
    for letter in word:
        if letter in "aeiou":
            count += 1

    return count
print(vowel_count(word='bitch'))