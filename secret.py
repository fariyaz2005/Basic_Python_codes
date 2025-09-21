#{ = where are you? 
#} = I am far away from you, are you need me ?
#or 
#[ = i am here tell me ?
#* = its important come right here fast 
#] = ok don't worry i will come fast 
#off = get offline now.
secret_symbol = ['{','}','[',']','*']
exit_command = 'off'

print("conversation only in secret code language :  ")

while True:
    user_1 = input("user 1 : ")
    if user_1.lower() == exit_command:
        print("get offline now. ")
        break
    elif user_1 in secret_symbol:
        print("user 1 want to say : ",user_1)
    else:
        print("user 1 : you are not this person ")
    
    user_2 = input("user 2 : ")
    if user_2.lower() == exit_command:
        print("get offline now. ")
        break
    elif user_2 in secret_symbol:
        print("user 2 want to say : ",user_2)
    else:
        print("user 2 : you are not this person ")
