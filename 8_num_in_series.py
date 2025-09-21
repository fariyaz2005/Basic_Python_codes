
numbers = []
print("Enter 8 numbers:")
for i in range(8):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("\nUnique numbers and their frequencies:")
for num, count in frequency.items():
    print(f"Number {num} appears {count} time(s)")
