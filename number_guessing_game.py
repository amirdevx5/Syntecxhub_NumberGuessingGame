"""
Number Guessing Game
Syntecxhub Internship - Week 1 Project 2

Features:
- Random number generation
- Higher/Lower hints with attempt counting
- Difficulty levels (range changes)
- Replay option with best (lowest) attempts tracking
"""

import random

# Stores best (lowest) attempts per difficulty for this session
best_scores = {"easy": None, "medium": None, "hard": None}

DIFFICULTY_RANGES = {
    "easy": (1, 50),
    "medium": (1, 100),
    "hard": (1, 200),
}


def choose_difficulty():
    """Ask the user to pick a difficulty level and return its name."""
    print("\nChoose difficulty:")
    print("1. Easy   (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard   (1-200)")

    choice_map = {"1": "easy", "2": "medium", "3": "hard"}

    while True:
        choice = input("Enter choice (1/2/3): ").strip()
        if choice in choice_map:
            return choice_map[choice]
        print("Invalid choice. Please enter 1, 2, or 3.")


def get_valid_guess(low, high):
    """Keep asking until the user enters a valid integer within range."""
    while True:
        guess_input = input(f"Enter your guess ({low}-{high}): ").strip()
        if not guess_input.lstrip("-").isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess_input)
        if guess < low or guess > high:
            print(f"Please enter a number between {low} and {high}.")
            continue

        return guess


def play_round(difficulty):
    """Play a single round of the guessing game and return attempts taken."""
    low, high = DIFFICULTY_RANGES[difficulty]
    secret_number = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}. Try to guess it!")

    while True:
        guess = get_valid_guess(low, high)
        attempts += 1

        if guess < secret_number:
            print("Higher! 📈")
        elif guess > secret_number:
            print("Lower! 📉")
        else:
            print(f"\n Correct! You guessed it in {attempts} attempts.")
            return attempts


def update_best_score(difficulty, attempts):
    """Update the best (lowest) score for a difficulty if this round was better."""
    current_best = best_scores[difficulty]
    if current_best is None or attempts < current_best:
        best_scores[difficulty] = attempts
        print(f"🏆 New best score for {difficulty}: {attempts} attempts!")
    else:
        print(f"Your best score for {difficulty} remains: {current_best} attempts.")


def main():
    print("=" * 45)
    print("      WELCOME TO NUMBER GUESSING GAME")
    print("=" * 45)

    while True:
        difficulty = choose_difficulty()
        attempts = play_round(difficulty)
        update_best_score(difficulty, attempts)

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing! Final best scores:")
            for level, score in best_scores.items():
                score_display = score if score is not None else "Not played"
                print(f"  {level.capitalize()}: {score_display}")
            print("Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
