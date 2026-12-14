# Warm-up: Guess the number
import random

secret = random.randint(1, 100)

for turn in range(7):
    guess = int(input("Guess 1-100: "))
    if guess == secret:
        print("Correct! Turns used:", turn + 1)
        break
    elif guess < secret:
        print("Higher")
    else:
        print("Lower")