import random
import string

def generate_password (length=15): #default length is 15
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def generate_password_with_length():
    length = input("Enter the desired password length (default is 15): ")
    if length.isdigit():
        length = int(length)
    else:
        length = 15
    return generate_password(length)

print("Welcome to the Password Generator!")
print("If you're having a hard time coming up with a secure password, this tool can help you generate one.")
print("Do you want to generate a password? (y/n)")

choice = input().lower()
while True:
    if choice == 'y':
        print("If you want to specify a password length, please enter it. Otherwise, press Enter to use the default length of 15.")
        password = generate_password_with_length()
        print(f"Your generated password is: {password}")
        choice = input("Do you want to generate another password? (y/n)")
    elif choice == 'n':
        print("Thank you for using the Password Generator. Goodbye!")
        break
    else:
        choice = input("Invalid input. Please enter 'y' to generate a password or 'n' to exit: ").lower()