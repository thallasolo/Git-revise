def is_even(n):
    if n % 2 == 0:
        return True
    else:
        None
print("Result: ",is_even(8))

def is_postive(n):
    if n > 0:
        return True
    else:
        False
print("Result : ",is_postive(10))

def max_of_two(a,b):
    if a > b:
        return a
    if b > a :
        return b
print("Result: ",max_of_two(20,30))
def grade(marks):
    if marks >= 40:
        return "pass"
    else:
        return "Fail"
print("Result: ",grade(67))