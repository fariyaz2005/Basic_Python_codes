my_tuple = (1, 0, 2, 0, 3, 4, 0)
new_tuple = tuple(x for x in my_tuple if x != 0)
print(new_tuple)  # Output: (1, 2, 3, 4)