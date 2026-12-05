# ======================
# Project Name: Day 13 - Skyline Showdown
# Section: Beginner Python Projects
# Description: Working with your own modules (data.py, art.py) and small, focused
#              functions. Two famous landmarks go head to head and the player picks
#              which one is taller. Each correct answer keeps the streak going;
#              one wrong answer ends the round.
# ======================

import random

# Our own modules: data lives in data.py, ASCII art lives in art.py
from art import LOGO
from data import LANDMARKS


def pick_landmark(exclude=None):
    """
    Returns a random landmark that is different from `exclude`
    and never the exact same height (so there is always a right answer).
    """
    while True:
        landmark = random.choice(LANDMARKS)
        if exclude is None:
            return landmark
        if landmark["name"] != exclude["name"] and landmark["height"] != exclude["height"]:
            return landmark


def describe(landmark):
    """Formats a landmark for display, e.g. 'Taipei 101, in Taipei, Taiwan'."""
    return f"{landmark['name']}, in {landmark['location']}"


def ask_choice(prompt, options):
    """Keeps asking until the user types one of the allowed options."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print(f"Please type one of: {', '.join(options)}")


def is_correct(guess, landmark_a, landmark_b):
    """Returns True if the guessed landmark ('a' or 'b') really is the taller one."""
    taller = "a" if landmark_a["height"] > landmark_b["height"] else "b"
    return guess == taller


def play_round():
    """
    Plays one round until the player is wrong or cancels.
    Returns (streak, cancelled): cancelled is True if the player typed 'x'.
    """
    streak = 0
    landmark_a = pick_landmark()
    landmark_b = pick_landmark(exclude=landmark_a)

    while True:
        print(f"\nCurrent streak: {streak}")
        print(f"\n----------------------------------------------------------")
        print(f"A: {describe(landmark_a)}")
        print(f"vs.")
        print(f"B: {describe(landmark_b)}")
        print(f"------------------------------------------------------------")

        guess = ask_choice("Which is taller? Type 'a' or 'b' or 'x' to cancel: ", ["a", "b", "x"])

        if guess == "x":
            print(f"\nGame cancelled. Your streak was {streak}.")
            return streak, True

        # Reveal both heights so the player learns something either way
        print(f"\n  {landmark_a['name']}: {landmark_a['height']} m")
        print(f"  {landmark_b['name']}: {landmark_b['height']} m")

        if not is_correct(guess, landmark_a, landmark_b):
            print(f"\nNope! Your streak ends at {streak}.")
            return streak, False

        streak += 1
        print("\nCorrect!")
        print("\n" + "*" * 45)

        # The challenger (B) becomes the new A, and a fresh challenger steps up
        landmark_a = landmark_b
        landmark_b = pick_landmark(exclude=landmark_a)


def main():
    print(LOGO)
    print("*********************************************")
    print("Welcome to Skyline Showdown!")
    print("Pick the taller landmark and keep your streak alive.")
    print("*********************************************")

    best_streak = 0

    while True:
        streak, cancelled = play_round()
        if streak > best_streak:
            best_streak = streak
            print("New best streak!")
        print(f"Best streak this session: {best_streak}")

        if cancelled:
            print("Thanks for playing. Goodbye!")
            break

        again = ask_choice("\nPlay again? Type 'y' or 'n': ", ["y", "n"])
        if again == "n":
            print("Thanks for playing. Goodbye!")
            break
        print("\n" * 3)


# Run the main function when the script is executed
if __name__ == "__main__":
    main()
