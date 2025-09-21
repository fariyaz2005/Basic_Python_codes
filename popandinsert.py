def addnumber(num1,num2):
    return num1+num2

def main():
        num1 = int(input("Enter the first number: "))
        num2 = int(input("Enter the second number: "))
        result = addnumber(num1,num2)
        print("The sum of",num1,"and",num2,"is:",result)
if __name__ =="__main__":
      main()