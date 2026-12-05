# ======================
# Project Name: Day 12 - Code Breaker
# Section: Beginner Python Projects
# Description: Python scope (local vs. global variables) and constants. The computer
#              picks a secret code of unique digits and the player has a limited number
#              of turns to crack it, with a hint under every digit of each guess.
# ======================

import random

from art import LOGO, TROPHY

# ----------------------
# Constants (global, never changed while the program runs)
# ----------------------
DIGITS = "0123456789"
MAX_TURNS = 10
DIFFICULTY_LEVELS = {
    "easy": 3,
    "normal": 4,
    "hard": 5,
}

# Hint symbols shown under each digit of a guess
RIGHT_SPOT = "✓"
WRONG_SPOT = "~"
NOT_IN_CODE = "✗"


def generate_code(length):
    """Returns a random code of `length` unique digits, e.g. '4719'."""
    return "".join(random.sample(DIGITS, length))


def get_hints(secret, guess):
    """
    Returns one hint symbol for each digit of the guess:
      ✓ = digit is in the code, in the right spot
      ~ = digit is in the code, but in a different spot
      ✗ = digit is not in the code at all
    """
    hints = []
    for position in range(len(guess)):
        digit = guess[position]
        if digit == secret[position]:
            hints.append(RIGHT_SPOT)
        elif digit in secret:
            hints.append(WRONG_SPOT)
        else:
            hints.append(NOT_IN_CODE)
    return hints


def ask_choice(prompt, options):
    """Keeps asking until the user types one of the allowed options."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print(f"Please type one of: {', '.join(options)}")


def get_guess(code_length, previous_guesses):
    """Keeps asking until the user enters a valid, new guess."""
    while True:
        guess = input(f"Enter a {code_length}-digit guess: ").strip()

        if not guess.isdigit():
            print(" - Use digits only (0-9).")
        elif len(guess) != code_length:
            print(f" - Your guess must be exactly {code_length} digits long.")
        elif len(set(guess)) != code_length:
            print(" - Each digit can only be used once.")
        elif guess in previous_guesses:
            print(" - You already tried that code.")
        else:
            return guess


def show_history(history):
    """Prints every guess so far, with its hints lined up under each digit."""
    print()
    for turn, (guess, hints) in enumerate(history, start=1):
        print(f"  Turn {turn:>2}:  {' '.join(guess)}")
        print(f"            {' '.join(hints)}")
    print()


def play_game():
    """Plays one round. Returns True if the player cracked the code."""
    # These variables are LOCAL: they only exist while this round is being played
    level = ask_choice("Choose a difficulty (easy/normal/hard): ", DIFFICULTY_LEVELS)
    code_length = DIFFICULTY_LEVELS[level]
    secret = generate_code(code_length)
    history = []

    print(f"\nI'm thinking of a {code_length}-digit code. Every digit is different.")
    print(f"You have {MAX_TURNS} turns to crack it.")
    print("After each guess you get a hint under every digit:")
    print(f"  {RIGHT_SPOT} = right digit, right spot")
    print(f"  {WRONG_SPOT} = right digit, wrong spot")
    print(f"  {NOT_IN_CODE} = digit is not in the code\n")

    # Show an example so players know how to read the hints before their first guess
    example_secret = "2140"
    example_guess = "1234"
    print(f"Example: if the secret code were {example_secret} and you guessed {example_guess}:")
    show_history([(example_guess, get_hints(example_secret, example_guess))])
    print("  1, 2 and 4 are in the code but in the wrong spots, and 3 is not in the code.\n")

    for turn in range(1, MAX_TURNS + 1):
        print(f"******************** TURN {turn}/{MAX_TURNS} ********************")
        previous_guesses = [entry[0] for entry in history]
        guess = get_guess(code_length, previous_guesses)

        hints = get_hints(secret, guess)
        history.append((guess, hints))

        if guess == secret:
            print(TROPHY)
            print(f"You cracked the code {secret} in {turn} turn(s)!")
            return True

        show_history(history)

    print("******************** GAME OVER ********************")
    print(f"Out of turns! The secret code was: {secret}")
    return False


def main():
    print(LOGO)
    print("*******************************************")
    print("Welcome to Code Breaker!")
    print("*******************************************")

    # Session score is local to main() and updated from play_game()'s return value
    # (no `global` keyword needed, unlike Day 11)
    wins = 0
    games_played = 0

    while True:
        if play_game():
            wins += 1
        games_played += 1
        print(f"\nScore - Codes cracked: {wins} of {games_played} game(s)")

        again = ask_choice("Play again? Type 'y' or 'n': ", ["y", "n"])
        if again == "n":
            print("Thanks for playing. Goodbye!")
            break
        print("\n" * 3)


# Run the main function when the script is executed
if __name__ == "__main__":
    main()
