import random
import json
from pathlib import Path

# File to save game data
DATA_FILE = Path(__file__).with_name("game_data.json")


# Default game statistics
def default_data():
    return {
        "best_score": 0,
        "games_played": 0,
        "games_won": 0,
        "games_lost": 0,
        "total_score": 0
    }


# Load saved data
def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        default = default_data()
        default.update(data)
        return default

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return default_data()


# Save game data
def save_data(data):
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        print("Warning: Could not save game data.")


# Select difficulty
def select_difficulty():
    print("\n========== SELECT DIFFICULTY ==========")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-200, 5 attempts)")
    print("=======================================")

    levels = {
        "1": ("Easy", 50, 10, 1),
        "2": ("Medium", 100, 7, 2),
        "3": ("Hard", 200, 5, 3)
    }

    while True:
        choice = input("Choose level (1/2/3): ").strip()

        if choice in levels:
            return levels[choice]

        print("Invalid choice! Please select 1, 2 or 3.")


# Display statistics
def show_statistics(data):
    print("\n========== GAME STATISTICS ==========")
    print("Games Played :", data["games_played"])
    print("Games Won    :", data["games_won"])
    print("Games Lost   :", data["games_lost"])
    print("Best Score   :", data["best_score"])
    print("Total Score  :", data["total_score"])
    print("=====================================")


# Main game
def play_game(data):
    level, max_number, max_attempts, multiplier = select_difficulty()

    secret_number = random.randint(1, max_number)
    attempts = 0
    hints_left = 2
    won = False

    print("\n===================================")
    print("          NUMBER GUESSING")
    print("===================================")
    print("Difficulty :", level)
    print(f"Guess a number between 1 and {max_number}")
    print("Attempts   :", max_attempts)
    print("Hints      :", hints_left)
    print("\nCommands: Type 'h' for hint")

    while attempts < max_attempts:

        user_input = input(
            f"\nAttempt {attempts + 1}/{max_attempts} - Enter guess: "
        ).strip().lower()

        # Hint system
        if user_input == "h":
            if hints_left > 0:
                if secret_number % 2 == 0:
                    print("Hint: The secret number is EVEN.")
                else:
                    print("Hint: The secret number is ODD.")

                hints_left -= 1
                print("Hints remaining:", hints_left)
            else:
                print("No hints left!")

            continue

        # Validate input
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input! Enter a whole number or 'h'.")
            continue

        # Check number range
        if guess < 1 or guess > max_number:
            print(f"Please enter a number between 1 and {max_number}.")
            continue

        attempts += 1

        # Check answer
        if guess == secret_number:
            won = True
            print("\nCongratulations! You guessed it!")
            print("Secret Number:", secret_number)
            print("Attempts Used:", attempts)
            break

        elif guess < secret_number:
            print("Too LOW! Try a bigger number.")

        else:
            print("Too HIGH! Try a smaller number.")

        print("Attempts left:", max_attempts - attempts)

    # Update score and statistics
    data["games_played"] += 1

    if won:
        data["games_won"] += 1

        # Score calculation
        score = (
            (100 + (max_attempts - attempts) * 10 + hints_left * 5)
            * multiplier
        )

        print("\nYour Score:", score)

        if score > data["best_score"]:
            data["best_score"] = score
            print("NEW HIGH SCORE!")

        else:
            print("Best Score:", data["best_score"])

        data["total_score"] += score

    else:
        data["games_lost"] += 1
        print("\nGAME OVER!")
        print("The secret number was:", secret_number)
        print("Your Score: 0")

    save_data(data)

    print("\nCurrent Statistics:")
    show_statistics(data)


# Main menu
def main():
    data = load_data()

    print("\n===================================")
    print("       WELCOME TO THE GAME")
    print("        NUMBER GUESSING")
    print("===================================")

    while True:
        print("\n1. Start New Game")
        print("2. View Statistics")
        print("3. View Rules")
        print("4. Exit Game")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            play_game(data)

        elif choice == "2":
            show_statistics(data)

        elif choice == "3":
            print("\n========== GAME RULES ==========")
            print("1. Guess the secret number.")
            print("2. Choose Easy, Medium or Hard.")
            print("3. You have limited attempts.")
            print("4. Type 'h' to get a hint.")
            print("5. Invalid inputs do not use attempts.")
            print("6. Score depends on difficulty.")
            print("7. Your best score is saved.")
            print("================================")

        elif choice == "4":
            print("\nThank you for playing!")
            print("Keep practicing. Keep improving!")
            break

        else:
            print("Invalid choice! Select 1, 2, 3 or 4.")


# Start the program
if __name__ == "__main__":
    main()