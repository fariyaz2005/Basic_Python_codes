mark = float(input("enter the mark : "))

if 90<= mark <= 100:
    grade="Ex"
elif 80<= mark <= 89:
    grade="o"
elif 70<= mark <= 79:
    grade="a"
elif 60<= mark <= 69:
    grade="b"
elif 50<= mark <= 59:
    grade="c"
elif 50< mark:
    grade="f"
else:
    grade = "invalid"
print("The student grade is : ",grade)