def duplicates(items):
    new = []
    for n in items:
     if n not in new:
            new.append(n)

    return new

print(duplicates(items=[1,2,3,2,4]))


def duplicates(items):
    new=[]
    for i in items:
        if i not in new:
            new.append(i)

    return new

print(duplicates(items=[1,2,3,4,3,2,5,]))




def merge(list1,list2):
    merged = []
    for i in  range (len(list1)):
        merged.append(list1)
        merged.append(list2)
    return merged

print(merge([3,2,6],[4,1,5]))

