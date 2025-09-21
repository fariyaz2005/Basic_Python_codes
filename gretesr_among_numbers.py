count = int(input("enter how many numbers you want : "))
gretest = None

for i in range(count):
    num = int(input(f"your entered number {i+1} is : "))
    if gretest is None or num>gretest:
        gretest = num
print("The greast number is : ",gretest)

