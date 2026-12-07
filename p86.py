password = input("Enter the password: ")

# Check length
if len(password) >= 8:
    print("Password is long enough")
else:
    print("Password too short (needs at least 8 characters)")

# Check type (just to see what it is)
print("Type of password:", type(password))