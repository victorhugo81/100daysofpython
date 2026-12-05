# Day 12 Project: Code Breaker

## Your Mission

Build a code-breaking game. The computer picks a secret code made of different digits, and the player has 10 turns to crack it. After each guess, a hint under every digit shows whether that digit is right, in the wrong place, or not in the code at all.

## What You Will Practice

- **Scope:** the difference between **local** and **global** variables
- **Constants:** values that never change, written in `CAPITAL_LETTERS`
- Getting random items with `random.sample()`
- Working with **tuples** and lists of tuples
- Returning a value from a function to update a score (instead of using `global`)

## How the Game Works

1. Show a logo and welcome message.
2. Ask for a difficulty. It sets how many digits the code has:

   | Difficulty | Digits |
   |------------|--------|
   | easy | 3 |
   | normal | 4 |
   | hard | 5 |

3. The computer picks a secret code. **No digit appears twice.**
4. Explain the hints with an example.
5. Ask for a guess. Ask again if the guess:
   - contains anything other than digits
   - is the wrong length
   - uses the same digit twice
   - has already been tried
6. Under each digit of the guess, show a hint:
   - `✓` the digit is in the code, in the right spot
   - `~` the digit is in the code, but in a different spot
   - `✗` the digit is not in the code
7. Show every guess so far with its hints.
8. The player wins if they crack the code within **10 turns**. Otherwise, reveal the code.
9. Show the session score and ask to play again.

### Example Output

If the secret code is `2140`:

```
******************** TURN 1/10 ********************
Enter a 4-digit guess: 1234

  Turn  1:  1 2 3 4
            ~ ~ ✗ ~

******************** TURN 2/10 ********************
Enter a 4-digit guess: 2140
CODE CRACKED!
You cracked the code 2140 in 2 turn(s)!
```

## Project Files

Create a folder called `day012` with two files:

| File | What goes in it |
|------|-----------------|
| `art.py` | Two variables: `LOGO` (your game's title art) and `TROPHY` (shown when the player wins) |
| `main.py` | The game |

## Step-by-Step Guide

### Step 1: Constants
At the top of `main.py`, create the values that never change:

```python
DIGITS = "0123456789"
MAX_TURNS = 10
DIFFICULTY_LEVELS = {"easy": 3, "normal": 4, "hard": 5}
```

Also make constants for the three hint symbols. These are **global**: every function can read them.

### Step 2: Make the code
Write `generate_code(length)`, which returns a string of `length` different digits.

*Hint:* `random.sample(DIGITS, 4)` picks 4 different items. Join them into a string with `"".join(...)`.

### Step 3: Work out the hints
Write `get_hints(secret, guess)`, which returns a list with one hint symbol per digit of the guess.

Test it with the example above: `get_hints("2140", "1234")` should give `["~", "~", "✗", "~"]`.

### Step 4: Get valid input
- Write `ask_choice(prompt, options)`, which keeps asking until the answer is one of the options. Use it for the difficulty and for "play again".
- Write `get_guess(code_length, previous_guesses)`, which keeps asking until the guess passes all four checks in **How the Game Works**.

### Step 5: Show the history
Store each turn as a tuple, `(guess, hints)`, in a list called `history`. Write `show_history(history)`, which prints every turn with the hints lined up under the digits.

### Step 6: Play one game
Write `play_game()`. Its variables (`secret`, `history`, etc.) are **local**: they only exist while that game is running. It returns `True` if the player won and `False` if not.

### Step 7: Keep score without `global`
In `main()`, keep `wins` and `games_played` as local variables. Update them using the value `play_game()` returns.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` (or `uv run main.py`) without errors
- [ ] The secret code never has a repeated digit
- [ ] `get_hints("2140", "1234")` returns `["~", "~", "✗", "~"]`
- [ ] All four kinds of invalid guess are rejected with a helpful message
- [ ] The history shows every guess with its hints lined up
- [ ] The game ends after 10 turns and reveals the code
- [ ] The score is tracked without using the `global` keyword
- [ ] Constants are written in `CAPITAL_LETTERS`

## Bonus Challenges

1. **Repeated digits.** Add an "expert" level where digits can repeat. Make sure the hints still make sense, for example when a digit appears twice in the guess but once in the code.
2. **Fewest turns.** Track the player's best (lowest) number of turns for each difficulty.
3. **Give up.** Let the player type `give up` to reveal the code early.
