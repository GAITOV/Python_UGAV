low =  1
high = 100
print("Welcome to the Number Guessing Game!")
print(f"I'm thinking of a number between {low} and {high}.")
import random
Answer = random.randint(low,high)
guess = None
attempts = 0
while guess != Answer:
    guess = input(f"Make a guess between {low} and {high}: ")
    if guess == "exit":
        print("Thanks for playing! Goodbye.")
        break
    if guess.isdigit() == False:
        print("Please enter a valid number.")
        continue
    guess = int(guess)
    if guess < low or guess > high:
        print(f"Please guess a number within the range of {low} to {high}.")
        continue
    if guess < Answer:
        print("Too low.")
        low = guess + 1
        attempts += 1
    elif guess > Answer:
        print("Too high.")
        high = guess - 1
        attempts += 1
    else:
        print(f"Congratulations! You've guessed the number {Answer} correctly!")
if guess != "exit":
    print(f"it took you {attempts+1} attempts.")