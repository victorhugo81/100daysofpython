# Day 5 Project: Number Guessing Game

## Your Mission

Build a game where the computer picks a secret number from 1 to 100 and the player tries to guess it. After each guess, the game says whether the guess was too high or too low.

## What You Will Practice

- `while` loops that run until something happens
- Leaving a loop early with `break`
- Counting with a variable (`attempts += 1`)
- Catching bad input with `try` / `except ValueError`

## How the Game Works

1. The computer picks a random whole number from 1 to 100.
2. Ask the player for a guess, or `q` to quit.
3. If the player types `q`, reveal the number and end the game.
4. If the input isn't a number, ask again.
5. Otherwise:
   - If the guess is too low, say so.
   - If the guess is too high, say so.
   - If the guess is right, congratulate the player, show how many tries it took and a trophy, and end the game.

### Example Output

```
Welcome to the Number Guessing Game!
Pick a number between 1 and 100. Try to guess it!
Enter your guess (or 'q' to quit): 50
 - Your guessed number is too high! Try again.
Enter your guess (or 'q' to quit): 25
 - Your guessed number is too low! Try again.
Enter your guess (or 'q' to quit): 37
 - Congratulations! You guessed it in 3 attempts.
```

## Project Files

Create a folder called `day005` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Pick the secret number
Import `random` and use `random.randint(1, 100)`.

*Hint:* While testing, print the secret number so you can check your logic. Remove that line when you're done.

### Step 2: Make the loop
Use `while True:` to keep asking for guesses. Use `break` to leave the loop when the game is over.

### Step 3: Handle quitting
Check for `q` **before** trying to turn the input into a number.

### Step 4: Compare the guess
Convert the guess with `int()`, inside a `try` block. Use `if` / `elif` / `else` to say whether it is too low, too high or correct.

### Step 5: Count the attempts
Start a variable at 0 and add 1 for each valid guess. Show the total when the player wins.

### Step 6: Add a trophy
Print ASCII art of a trophy when the player wins.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] "Too high" and "too low" are always correct
- [ ] Typing `q` shows the secret number and ends the game
- [ ] Typing `abc` asks again and does **not** count as an attempt
- [ ] The number of attempts is correct when the player wins

## Bonus Challenges

1. **Difficulty levels.** Easy gives 10 guesses and hard gives 5. If the player runs out, they lose.
2. **Out of range.** Warn the player if they guess below 1 or above 100.
3. **Getting warmer.** Say `Very close!` when the guess is within 5 of the secret number.
