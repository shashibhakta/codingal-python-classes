import random 
secret = random(1, 50)
attempts = 5
print("Welcome to the number Guessing Game!")
print("Guess the secret number between 1 and 50. You have 5 attempts to guess the number.")
while attempts > 0:
    guess = int(input("\nEnter your guess: "))
    if guess == secret:
        print("Congratulations! You guessed the secret number!")
        break
    else:
        attempts = attempts - 1
        diff = abs(secret - guess)
        if diff <= 5:
            print("hint: Hot!")
        elif diff <= 12:
            print("hint: Warm!")
        elif diff <= 25:
            print("hint: Cold!")
        else:
            print("hint: Ice cold!")
        print("Remaining lives: ", end="")
        for i in range(attempts):
            print("❤️", end=" ")
        print()
if attempts == 0:
    print("\nGame Over! You ran out of at attempts. The secret number was", secret)