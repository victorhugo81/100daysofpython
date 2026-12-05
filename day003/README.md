# Day 3 Project: Rock, Paper, Scissors

## Your Mission

Build a game of Rock, Paper, Scissors where the player plays against the computer. The computer makes a random choice, and the program shows both choices as ASCII art and announces the winner.

## What You Will Practice

- Generating random numbers with the `random` module
- Storing items in a **list** and getting them by **index**
- Combining conditions with `and` and `or`
- Checking that input is valid before using it

## How the Game Works

1. Show the rules: `Rock = 0`, `Paper = 1`, `Scissors = 2`.
2. Ask the player to type 0, 1 or 2.
3. If the input is not 0, 1 or 2, tell the player they typed something invalid and they lose.
4. Show the player's choice as ASCII art.
5. The computer picks a random number from 0 to 2. Show its choice as ASCII art.
6. Decide the result:
   - Rock beats scissors
   - Paper beats rock
   - Scissors beats paper
   - The same choice is a draw

### Example Output

```
Rock = 0
Paper = 1
Scissors = 2

What do you choose? 1

    (picture of paper)

Computer chose:
    (picture of rock)

You win!
```

## Project Files

Create a folder called `day003` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Draw the hands
Make three variables, `rock`, `paper` and `scissors`, each holding ASCII art of a hand. Put them in a list:

```python
game_images = [rock, paper, scissors]
```

Now `game_images[0]` is rock, `game_images[1]` is paper and `game_images[2]` is scissors.

### Step 2: Get the player's choice
Ask for a number and **check it before converting it**. If it isn't a digit, or isn't 0, 1 or 2, print a message and end the game.

*Hint:* `"1".isdigit()` is `True`, but `"abc".isdigit()` is `False`.

### Step 3: The computer's choice
Import `random` and use `random.randint(0, 2)` to pick the computer's choice.

### Step 4: Decide the winner
Write one `if` statement that checks all three ways the player can win, joined with `or`. Then use `elif` for a draw and `else` for a loss.

### Step 5: Use a `main()` function
Put everything inside `main()` and end the file with `if __name__ == "__main__": main()`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] All three player choices show the correct picture
- [ ] The computer's choice changes between games
- [ ] Wins, losses and draws are all decided correctly (test every combination)
- [ ] Typing `5` or `abc` does not crash the program

## Bonus Challenges

1. **Best of three.** Play three rounds and keep score.
2. **Play again.** Ask the player if they want another game.
3. **Words too.** Let the player type `rock`, `paper` or `scissors` as well as 0, 1 or 2.
