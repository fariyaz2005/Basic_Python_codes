bengali = float(input("enter your bengali marks : "))
english = float(input("enter your english marks : "))
history = float(input("enter your history marks : "))
political_sc = float(input("enter your political science marks : "))
geography = float(input("enter your geography marks : "))

total_marks = bengali+english+history+political_sc+geography
total_percantage = (total_marks/500)*100


if (bengali >= 33)and(english >= 33)and(history >= 33)and(political_sc >= 33)and(geography >=33):
    if total_percantage >= 40:
        print("congratulation you are pass.")
        print(f"your toto]al percentage is : {total_percantage:.2f}%")
    else:
        print("your are fail percentage is less than 40%.")
        print(f"your toto]al percentage is : {total_percantage:.2f}%")
else:
    print("you are fail score less than 33%.")
