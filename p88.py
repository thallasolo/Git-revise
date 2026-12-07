def reverse():
    reverse_word = "" 
    word = input("Enter the word: ")
    for letter in word:
        reverse_word = letter + reverse_word

    return reverse_word

print(reverse())

def reverse(word):
    reverse_word = ""
    for  l in word:
        reverse_word = l + reverse_word
    return reverse_word
print(reverse(word='rahul'))