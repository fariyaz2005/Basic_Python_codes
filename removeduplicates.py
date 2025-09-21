def removeduplicates(input_list):
    return list(set(input_list))
original_list = (input("enter the list : "))
input_list = list(map(int, original_list.split()))
original_list = removeduplicates(input_list)
print(original_list)