import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")

while True:
    guess = int(input("Guess a number (1-100): "))
    attempts += 1

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        score = max(0, 100 - (attempts - 1) * 10)
        print("Correct!")
        print("Attempts:", attempts)
        print("Score:", score)
        break