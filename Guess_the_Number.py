import random

theNumber = random.randrange(0, 1000)
tries = 1

for tries in range(0, 5, 1):
    try:
        response = int(input("Guess the number out of 1000: "))
        tries = tries + 1
        percentage = (response/theNumber) * 100.0
        percentage = f"{percentage:.1f}"
        if percentage == 100:
            print("Congratulations, you've guessed the right number!")
            break
        elif response == 314159:
            print(theNumber)
        elif tries == 3 and float(percentage) >= 80.0 and float(percentage) <= 120.0:
            print(f"So close! The correct number was {theNumber}")
        elif tries == 3 and float(percentage) <= 80.0:
            print(f"You've reached the max number of attempts, the correct number was {theNumber}")
        else:
            print(f"You are {float(percentage)}% away from the number\n")

    except ValueError:
        print("Please enter a valid number (No [special] characters).\n")

