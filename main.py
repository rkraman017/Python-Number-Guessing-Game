
import random

print("====================================")
print("       NUMBER GUESSING GAME")
print("====================================")

print("\nSelect Difficulty:")
print("1. Easy")
print("2. Medium")
print("3. Hard")

choice = input("\nEnter your choice (1-3): ")
if choice == "1":
    max_number = 50
    max_attempts = 10
    level = "Easy"

elif choice == "2":
    max_number = 100
    max_attempts = 7
    level = "Medium"

elif choice == "3":
    max_number = 500
    max_attempts = 5
    level = "Hard"

else:
    print("Invalid choice!")
    exit()

secret_number = random.randint(1, max_number)
attempts = 0

print(f"\nDifficulty: {level}")
print(f"Guess a number between 1 and {max_number}")
print(f"You have {max_attempts} chances.")

while attempts < max_attempts:

    try:
        guess = int(input("\nEnter your guess: "))
        if guess < 1 or guess > max_number:
            print(f"Enter a number between 1 and {max_number}.")
            continue
        attempts += 1
        if guess == secret_number:
            print("\nCongratulations! You won!")
            print("Correct number:", secret_number)
            print("Total attempts:", attempts)
            break
        elif guess > secret_number:
            print("Too High! Try a smaller number.")
        else:
            print("Too Low! Try a bigger number.")
        print("Remaining chances:", max_attempts - attempts)
    except ValueError:
        print("Please enter a valid number!")
else:
    print("\nGAME OVER!")
    print("Correct number was:", secret_number)
