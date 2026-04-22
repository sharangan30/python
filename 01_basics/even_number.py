def even_numbers(n):
    # returns a list of even numbers from a list
    even_list = []
    for i in n:
        if i % 2 == 0:
            even_list.append(i)
    return even_list

# Another way of returning lists is to use list comprehension
# Structure: [expression for item in iterable if condition]

def even_num_lc(n):
    return [i for i in n if i % 2 == 0]

print(even_num_lc([3, 7, 4, 10, 5, 8]))