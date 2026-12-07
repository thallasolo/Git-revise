def remove_duplicates(numbers):
    result = []
    for n in numbers:
        if n not in result:      # check against result list, not a string
            result.append(n)
    return result

print(remove_duplicates([1, 2, 2, 3, 1]))  # [1, 2, 3]


def remove_duplicates(numbers):
    result = []
    for n in numbers:
        if n not in result:
            result.append(n)
    return result

print(remove_duplicates([1,2,3,4,4]))


def second_largest(numbers):
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n

def merge(list1, list2):
    merged = []
    for i in range(len(list1)):
        merged.append(list1[i])   # ✅ item at index i
        merged.append(list2[i]) 
        merged.sort()  # ✅ item at index i
    return merged

print(merge([1, 3, 5], [2, 7, 6]))
# [3, 4, 2, 1, 6, 5]