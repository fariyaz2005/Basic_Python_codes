numbers = []
for i in range(8):
    num = int(input(f"Enter the numbers {i+1} : "))
    numbers.append(num)

unique_num = set(numbers)

print("Unique numbers : ")
for numbers in unique_num:
    print(numbers)