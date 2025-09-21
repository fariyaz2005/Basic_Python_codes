 #write a py program take input a tuple from user and count the number of zero and if any zero not there from input print there is no zero in tuple
user_input = input("enter the elements for tuple : ")
elements = user_input.split(',')
new_tuple = tuple(int(x.strip())for x in elements) 
zero_count = new_tuple.count(0)

if zero_count == 0:
    print("the number of zero is null ")
else:
    print(f"the number of zero in tuple is : {zero_count}")
