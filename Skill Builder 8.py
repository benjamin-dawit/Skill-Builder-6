import random


def guessing_game():
    # Generate a random number between 1 and 10
    secret_number = random.randint(1, 10)
    attempts = 3

    print("Welcome to the Guessing Game!")
    print("I am thinking of a number between 1 and 10.")
    print(f"You have {attempts} tries to guess it correctly.")

    # Loop runs as long as the player has attempts left
    while attempts > 0:
        user_input = input(f"Enter your guess ({attempts} tries remaining): ")

        # Input Validation Block
        try:
            # Convert input to an integer
            guess = int(user_input)

            # Check if the integer is within the valid 1-10 range
            if guess < 1 or guess > 10:
                print("Error: Please enter a whole number strictly between 1 and 10.")
                continue  # Restarts the loop without losing a try

        except ValueError:
            # Catches strings, decimals, or blank inputs
            print("Error: Invalid input. You must enter a whole number.")
            continue  # Restarts the loop without losing a try

        # Game Logic Block (Runs only if input is a valid 1-10 integer)
        if guess == secret_number:
            print(f"Congratulations! You guessed the correct number: {secret_number}!")
            return  # Ends the game early since they won
        else:
            print("Incorrect guess.")
            attempts -= 1  # Deduct a try for a valid but wrong guess

    # Executed only if the loop finishes and attempts reach 0
    print(f"Game Over! You've run out of tries. The correct number was {secret_number}.")

# Run the game
guessing_game()
