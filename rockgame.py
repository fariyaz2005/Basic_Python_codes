import random

def computer_choice():
    choice = ['stone', 'paper', 'scissor']
    return random.choice(choice)

def user_choice():
    choice = input("Enter your choice (stone, paper, scissor): ").lower()
    while choice not in ['stone', 'paper', 'scissor']:
        print("Invalid choice")
        choice = input("Enter your choice again (stone, paper, scissor): ").lower()
    return choice

def winner(computer, user):
    if user == computer:
        return "The result is a tie."
    elif (user == 'stone' and computer == 'scissor') or \
         (user == 'paper' and computer == 'stone') or \
         (user == 'scissor' and computer == 'paper'):
        return "You win!"
    else:
        return "You lost."

def play_game():
    print("Let's play the game!")
    user = user_choice()
    computer = computer_choice()
    print(f"\nYour choice: {user}")
    print(f"Computer's choice: {computer}")
    result = winner(computer, user)
    print(result)

# Run the game
play_game()