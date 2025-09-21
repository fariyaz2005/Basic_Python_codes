#marks = []
#for i in range(6):
#    mark = int(input(f"enter the mark of student {i+1} : "))
 #   marks.append(mark)
#print("after shorted the marks is : ")
#for i in range(6):
 #   print(f"the mark of student {i+1} : {marks[i]}")



marks = []
for i in range(6):
    mark = float(input(f"Enter marks of student {i + 1}: "))
    marks.append(mark)
marks.sort()
print("\nMarks in sorted order:")
for i, mark in enumerate(marks, start=1):
    print(f"Student {i}: {mark}")
