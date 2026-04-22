# Takes a list and returns the sum of the list
def list_sum(n):
    total = 0
    for i in n:
        total += i
    return total

# Takes a list and returns the largest number without using max
def list_max(n):
    if not n:
        raise ValueError("List is empty")
    largest = n[0]
    for i in n:
        if i > largest:
            largest = i
    return largest

# Takes two lists and returns a new list with only the elements that appear in both
def list_common(n,m):
    l = []
    for i in n:
        for j in m:
            if i == j:
                l.append(i)
    return l

def list_commonv2(n,m):
    return [i for i in n if i in m]

print(list_sum([1, 2, 3, 4, 5]))
print(list_max([3, 1, 7, 2, 9]))
print(list_max([]))
print(list_commonv2([1, 2, 3, 4], [2, 4, 6]))