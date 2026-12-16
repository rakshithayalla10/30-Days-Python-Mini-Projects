
import random

print("===== NUMBER GUESSING GAME =====")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100!")

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        elif guess > secret_number:
            print("Too high! Try a lower number.")

        else:
            print("Congratulations! You guessed correctly!")
            print(f"The number was {secret_number}.")
            print(f"Total attempts: {attempts}")
            break

    except ValueError:
        print("Invalid input! Please enter a number.")
