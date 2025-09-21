scam_message = ["click the link if you want to become millioner","you win the prize click to recive","share your otp to win","share your id to win"]
comment = input("enter your message : ")

scam = False
for message in scam_message:
    if comment in message:
        scam = True
        break

if scam:
    print("donot do this it is a scam message.")
else:
    print("it is safe. ")