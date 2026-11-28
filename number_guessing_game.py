import random


def choose_difficulty():
    """Ask the player to choose a difficulty level."""
    difficulties = {
        "1": {"name": "Easy", "minimum": 1, "maximum": 10, "attempts": 5},
        "2": {"name": "Medium", "minimum": 1, "maximum": 50, "attempts": 7},
        "3": {"name": "Hard", "minimum": 1, "maximum": 100, "attempts": 10}
    }

    print("\nChoose your difficulty:")
    print("1. Easy   (1 to 10, 5 attempts)")
    print("2. Medium (1 to 50, 7 attempts)")
    print("3. Hard   (1 to 100, 10 attempts)")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()

        if choice in difficulties:
            return difficulties[choice]

        print("Invalid choice. Please enter 1, 2, or 3.")


def play_game():
    """Run one round of the number guessing game."""
    print("\n===== NUMBER GUESSING GAME =====")

    difficulty = choose_difficulty()
    minimum = difficulty["minimum"]
    maximum = difficulty["maximum"]
    attempts_left = difficulty["attempts"]

    secret_number = random.randint(minimum, maximum)

    print(f"\nYou selected {difficulty['name']} difficulty.")
    print(f"I have chosen a number between {minimum} and {maximum}.")
    print(f"You have {attempts_left} attempts to guess it.")

    while attempts_left > 0:
        user_input = input("\nEnter your guess: ").strip()

        # Check that the input contains only digits.
        if not user_input.isdigit():
            print("Invalid input. Please enter a whole number.")
            continue

        guess = int(user_input)

        # Check that the guess is within the selected range.
        if guess < minimum or guess > maximum:
            print(f"Please enter a number between {minimum} and {maximum}.")
            continue

        attempts_left -= 1

        if guess == secret_number:
            print("\nCongratulations! You guessed the correct number.")
            print(f"You guessed it with {difficulty['attempts'] - attempts_left} attempt(s).")
            break
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

        print(f"Attempts remaining: {attempts_left}")

    else:
        print("\nGame over! You used all your attempts.")
        print(f"The correct number was {secret_number}.")


def main():
    """Start the game and allow the player to play again."""
    while True:
        play_game()

        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if play_again not in ("yes", "y"):
            print("\nThank you for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
