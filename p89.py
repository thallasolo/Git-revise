def pallindrome(word):
    reverse = ""
    for l in word:
        reverse = l + reverse

    if word == reverse:
        return True
    else:
        return False

print(pallindrome(word='level'))