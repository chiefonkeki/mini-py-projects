import random

def number_guessing_game():
    number = random.randint(1, 100)
    while True:
        guess = input("Make a guess (or type 'q' to quit): ")
        if guess.lower() == 'q':
            print("Thanks for playing! Goodbye.")
            break
        else:
            try:
                guess = int(guess)
                if guess < 1 or guess > 100:
                    print("My number is between 1 and 100. Please try again.")
                elif guess < number:
                    print("Wrong! Try higher.")
                elif guess > number:
                    print("Wrong! Try lower.")
                else:
                    print(f"Congratulations! You've guessed my number correctly!")
                    print(f"My number was {number}.")
                    break
            except:
                print("Invalid input. Please enter a number between 1 and 100 or 'q' to quit.")

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")


guess = None
choice = input("Do you want to play the game (y/n)? ")

while True:
    if choice.lower() == 'y':
        number_guessing_game()
        choice = input("Do you want to play again (y/n)? ")
    elif choice.lower() == 'n':
        print("Thanks for playing! Goodbye.")
        break
    else:
        choice = input("Invalid input. Please enter 'y' to play or 'n' to quit: ")
    
