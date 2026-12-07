def vowel_count(word):
    count = 0
    for letter in word:
        if letter in "aeiou":
            count += 1

    return count
print(vowel_count(word='solomon'))

def reverse():
    reverse_word = ""
    word = input("Enter the word: ")
    for letter in word:
        reverse_word = letter + reverse_word   # ✅ letter, not word
    return reverse_word

print(reverse())
def is_palindrome(s):
    reverse = ""
    for letter in s:
        reverse = letter + reverse   # ✅ letter first, then reverse
    if s == reverse:
        return True
    else:
        return False

print(is_palindrome("hello"))  # False
print(is_palindrome("madam"))  # True
def count_words(s):
    words = s.split()
    return len(words)
print(count_words(s='i love my dumb ass college'))

def title(s):
    words = s.split()
    capitalized  = []
    for cap in words:
        capitalized.append(cap.capitalize())
    return " ". join(capitalized)

print(title("jesus is the  king "))