# Day 11 Project: Blackjack

## Your Mission

Build a simplified game of Blackjack where the player plays against the computer (the dealer). The goal is to get a hand as close to 21 as possible without going over.

## What You Will Practice

- Breaking a bigger program into **functions** that each do one job
- Functions that **return** values, including returning two values at once
- Working with lists: `append()`, `remove()`, `sum()`, `len()`
- **Global variables** and the `global` keyword

## The Rules

- Cards are drawn from an endless deck, so the same card can come up many times.
- Number cards are worth their number. Jack, Queen and King are worth **10**.
- An Ace is worth **11**, or **1** if 11 would take the hand over 21.
- A **Blackjack** is exactly 21 with the first two cards. It beats every other hand.
- Going over 21 is a **bust**, and you lose, even if the dealer also busts.
- The dealer must keep drawing until their score is 17 or more.

## How the Game Works

1. Ask: `Do you want to play a game of Blackjack? Type 'y' or 'n':`
2. Deal two cards to the player and two to the computer.
3. Show the player's cards and score, and the computer's **first** card only.
4. If anyone has Blackjack, or the player is over 21, the player's turn ends.
5. Otherwise, ask the player `y` to draw another card or `n` to stop. Repeat from step 3.
6. The computer draws cards until it has 17 or more (or a Blackjack).
7. Show both final hands and scores, and announce the result.
8. Update and show the running score: wins, losses and draws.
9. Go back to step 1.

### Example Output

```
Your cards: [10, 6], current score: 16
Computer's first card: 9
Type 'y' to get another card, type 'n' to pass: y
Your cards: [10, 6, 4], current score: 20
Computer's first card: 9
Type 'y' to get another card, type 'n' to pass: n
Your final hand: [10, 6, 4], final score: 20
Computer's final hand: [9, 8], final score: 17
You win 😃

Score — Wins: 1 | Losses: 0 | Draws: 0
```

## Project Files

Create a folder called `day011` with two files:

| File | What goes in it |
|------|-----------------|
| `art.py` | A variable named `LOGO` with ASCII art for your game |
| `main.py` | The game |

## Step-by-Step Guide

### Step 1: Deal a card
Write `deal_card()`, which returns a random card from this list:

```python
cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
```

The extra 10s stand for the Jack, Queen and King. The 11 is the Ace.

### Step 2: Score a hand
Write `calculate_score(cards)`:
- If the hand is exactly 21 with two cards, return `0`. This is a special code that means **Blackjack**.
- While the hand has an 11 and is over 21, swap the 11 for a 1.
- Return the total.

### Step 3: Compare the hands
Write `compare(user_score, computer_score)`. It returns **two values**: a message and the outcome (`"win"`, `"lose"` or `"draw"`).

Check the situations in this order, because the order matters:
1. The player busted.
2. It's a draw.
3. The computer has Blackjack.
4. The player has Blackjack.
5. The computer busted.
6. Otherwise, the higher score wins.

### Step 4: Play one game
Write `play_game()`, which deals the cards, runs the player's turn, runs the computer's turn, and prints the result.

### Step 5: Keep score
Create `wins`, `losses` and `draws` at the top of the file. Because `play_game()` changes them, it needs `global wins, losses, draws` on its first line.

### Step 6: Play again
Use a `while` loop that keeps starting new games while the player types `y`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] Only the computer's first card is shown during the player's turn
- [ ] An Ace counts as 1 when 11 would bust the hand
- [ ] A two-card 21 counts as Blackjack
- [ ] The computer always ends with 17 or more (or Blackjack)
- [ ] Busting always loses, even if the computer busts too
- [ ] The wins, losses and draws are counted correctly

## Bonus Challenges

1. **Betting.** Start the player with $100 and let them bet on each hand.
2. **Real deck.** Use a 52-card deck that runs out, and shuffle a new one when it's empty.
3. **No globals.** Make `play_game()` return the outcome and keep the score inside a `main()` function instead of using `global`.
