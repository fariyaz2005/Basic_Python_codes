import random

def coin_toss():
    result = random.choice(['Heads', 'Tails'])
    return result

print("Welcome to Coin Toss!")
while True:
    input("Press Enter to toss the coin...")
    print("Result:", coin_toss())
    again = input("Do you want to toss again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break
