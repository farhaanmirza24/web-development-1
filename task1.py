import random

def guessing_game():
    """
    A basic number guessing game.
    """
    # 1. Define the range and the secret number
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")
    secret_number = random.randint(1, 10)
    max_guesses = 3
    guesses_taken = 0
    
    # 2. Use a loop for the game attempts
    while guesses_taken < max_guesses:
        try:
            # Get user input
            guess = int(input(f"Take a guess (Attempt {guesses_taken + 1}/{max_guesses}): "))
            
            # Check if the guess is within the valid range
            if not (1 <= guess <= 10):
                print("Please guess a number between 1 and 10.")
                continue

            guesses_taken += 1
            
            # 3. Use conditional statements to check the guess
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                # Correct guess - break the loop
                print(f"\nCongratulations! You guessed the number {secret_number} in {guesses_taken} attempts.")
                return # Exit the function
                
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Executed if the loop finishes without a correct guess
    print(f"\nGame over! You ran out of guesses.")
    print(f"The number I was thinking of was {secret_number}.")

# Run the game
guessing_game()