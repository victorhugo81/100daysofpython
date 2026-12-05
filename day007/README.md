# Day 7 Project: Hangman

## Your Mission

Build a game of Hangman. The computer picks a secret word and the player guesses one letter at a time. The player has 6 lives, and each wrong letter costs one life and adds to the hangman drawing.

## What You Will Practice

- `while` loops that run until the game is over
- `for` loops over the letters of a word
- Using lists to keep track of guesses
- Checking whether something is in a list or string with `in`
- Splitting a program across **several files** and importing them

## How the Game Works

1. Show a logo. Pick a random word from a word list.
2. Tell the player how many letters the word has.
3. Ask the player to guess a letter.
   - If they type more or less than one character, ask again.
   - If they already guessed that letter, tell them and ask again (no life lost).
4. Show the word with correct letters filled in and blanks (` _ `) for the rest.
5. If the letter is not in the word, the player loses a life.
6. Show the hangman drawing for the number of lives left, and the list of wrong guesses.
7. The game ends when:
   - The player fills in every letter: **they win** and see a trophy.
   - The player runs out of lives: **they lose** and the word is revealed.

### Example Output

```
Hint: The name you are looking for has 4 letters.
******************** 6/6 LIVES LEFT ********************
Guess a letter: o
Word to guess:  _ o _  _
******************** 6/6 LIVES LEFT ********************
Guess a letter: z
Word to guess:  _ o _  _
You guessed 'z', that is not in the word. You lose a life.
Wrong guesses: ['z']
```

## Project Files

Create a folder called `day007` with three files:

| File | What goes in it |
|------|-----------------|
| `hangman_words.py` | A list named `word_list` with at least **20 words** on a theme you choose (e.g. animals, countries or characters from a show). Use lowercase. |
| `hangman_art.py` | A list named `HANGMANART` with **7 drawings**, plus a `LOGO` and a `TROPHY`. |
| `main.py` | The game. It imports from the other two files. |

Order the drawings so that `HANGMANART[lives]` shows the right picture: `HANGMANART[6]` is the empty gallows and `HANGMANART[0]` is the full hangman.

## Step-by-Step Guide

### Step 1: Set up your files
Create `hangman_words.py` and `hangman_art.py`, then import them in `main.py`:

```python
from hangman_art import HANGMANART, LOGO, TROPHY
from hangman_words import word_list
```

### Step 2: Pick a word
Use `random.choice(word_list)`. Print the number of letters with `len()`.

### Step 3: The game loop
Create `lives = 6`, `game_over = False` and two empty lists, `correct_letters` and `wrong_letters`. Loop with `while not game_over:`.

### Step 4: Check the guess
- Use `.strip().lower()` on the input.
- If the length isn't exactly 1, use `continue` to ask again.
- If the letter is already in either list, warn the player and `continue`.

### Step 5: Show the word
Loop over each letter in the word and build a `display` string: show the letter if it has been guessed, or ` _ ` if not.

### Step 6: Right or wrong
If the guess is in the word, add it to `correct_letters`. Otherwise, add it to `wrong_letters` and subtract one life.

### Step 7: Win or lose
- If `lives` reaches 0, the player loses.
- If there are no blanks left in `display`, the player wins.
- Otherwise, print the drawing and the wrong guesses, then keep going.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] The word is different each game
- [ ] Guessing the same letter twice doesn't cost a life
- [ ] Typing nothing or two letters asks again
- [ ] A letter that appears twice (like the `o` in `goku`) fills in both spots
- [ ] The drawing matches the number of lives left
- [ ] The game ends correctly on both a win and a loss

## Bonus Challenges

1. **Hints.** Let the player type `hint` to reveal one letter, but it costs a life.
2. **Categories.** Make several word lists and let the player choose one.
3. **Play again.** Ask the player if they want another game and keep a win/loss score.
