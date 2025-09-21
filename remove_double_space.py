def remove_double_space(text):
    return' '.join(text.split())
input_string = input("enter the false string : ")
correct_string = remove_double_space(input_string)
print(correct_string)