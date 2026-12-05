# Day 13 Project: Skyline Showdown

## Your Mission

Build a **higher-or-lower** game that runs in the terminal. The game shows two famous landmarks, and the player guesses which one is taller. Each correct guess adds one to the player's streak. One wrong guess ends the round.

## What You Will Practice

- Creating your own **modules** and **importing** them into another file
- Writing **small functions** that each do one job
- Storing data in a **list of dictionaries**
- **Returning more than one value** from a function
- **Validating user input** so the game never crashes on a typo

## How the Game Works

1. When the game starts, show a logo and a welcome message.
2. Show two landmarks, **A** and **B**, with their name and location (not their height).
3. Ask the player: `Which is taller? Type 'a' or 'b' or 'x' to cancel:`
4. After the player answers, reveal the height of both landmarks.
5. **If the player is right:**
   - Add one to the streak.
   - Landmark B becomes the new A.
   - Pick a new landmark for B.
   - Ask again.
6. **If the player is wrong:** Tell them their final streak and end the round.
7. **If the player types `x`:** Show their streak and quit the game.
8. After a round ends, show the **best streak** of the session. Then ask: `Play again? Type 'y' or 'n':`

### Example Output

```
Current streak: 2

----------------------------------------------------------
A: Eiffel Tower, in Paris, France
vs.
B: Space Needle, in Seattle, USA
----------------------------------------------------------
Which is taller? Type 'a' or 'b' or 'x' to cancel: a

  Eiffel Tower: 330 m
  Space Needle: 184 m

Correct!
```

## Project Files

Create a folder called `day013` with three files:

| File | What goes in it |
|------|-----------------|
| `data.py` | A list named `LANDMARKS`. Each landmark is a dictionary with a `name`, `location` and `height` (in meters). Include at least **15 landmarks**. |
| `art.py` | A variable named `LOGO` that holds ASCII art for your game's title. |
| `main.py` | All of the game logic. It imports from the other two files. |

Here is what one landmark in `data.py` should look like:

```python
LANDMARKS = [
    {"name": "Eiffel Tower", "location": "Paris, France", "height": 330},
    # ...add more landmarks here
]
```

Research the heights yourself and round them to the nearest meter. **No two landmarks may have the same height.** Otherwise some questions would have no right answer.

## Step-by-Step Guide

Build and test the game one step at a time. Don't write everything at once.

### Step 1: Set up your modules
Create `data.py` and `art.py`. In `main.py`, import them:

```python
from art import LOGO
from data import LANDMARKS
```

Test it: print `LOGO` and `len(LANDMARKS)` to make sure the imports work.

### Step 2: Pick random landmarks
Write a function `pick_landmark(exclude=None)` that returns a random landmark from `LANDMARKS`.
- If `exclude` is given, the landmark returned must **not** be the same landmark as `exclude`.

*Hint:* Look up `random.choice()`. A `while` loop can keep picking until you get one that is allowed.

### Step 3: Display a landmark
Write a function `describe(landmark)` that returns a string like:
`Taipei 101, in Taipei, Taiwan`

### Step 4: Get valid input
Write a function `ask_choice(prompt, options)` that keeps asking the question until the player types one of the allowed options.
- Remove extra spaces and accept upper- or lowercase (`" A "` should count as `"a"`).
- If the answer is not allowed, tell the player which options they can type.

You can use this one function for both the "a/b/x" question and the "y/n" question.

### Step 5: Check the answer
Write a function `is_correct(guess, landmark_a, landmark_b)` that returns `True` if the player picked the taller landmark and `False` otherwise.

### Step 6: Play one round
Write a function `play_round()` that runs the game loop from **How the Game Works** (steps 2 to 7).
- It must **return two values**: the final streak and whether the player cancelled. For example, `return streak, True`.

### Step 7: Put it all together
Write a `main()` function that:
- Shows the logo and welcome message
- Calls `play_round()` and unpacks its two return values
- Keeps track of the best streak in the session
- Quits if the player cancelled. Otherwise it asks to play again.

End your file with:

```python
if __name__ == "__main__":
    main()
```

## Before You Submit: Checklist

- [ ] The game runs with `python3 main.py` (or `uv run main.py`) without errors
- [ ] `data.py` has at least 15 landmarks, all with different heights
- [ ] The two landmarks shown are never the same landmark
- [ ] Typing something invalid (like `z` or nothing at all) asks the question again instead of crashing
- [ ] Both heights are shown after every guess
- [ ] B becomes the new A after a correct answer
- [ ] Typing `x` ends the game and shows the streak
- [ ] The best streak is shown after each round
- [ ] Each function has a short docstring explaining what it does

## Bonus Challenges

Finished early? Try one or more of these:

1. **Show the difference.** After each answer, show how much taller the winner is, e.g. `Eiffel Tower is 146 m taller`.
2. **Difficulty levels.** On "hard", only pair landmarks whose heights are within 100 m of each other.
3. **Feet too.** Show heights in both meters and feet (1 m = 3.281 ft).
4. **No repeats.** Don't show the same landmark twice in one round until every landmark has been used.
5. **New category.** Make a second data list, like mountains or animals' top speeds, and let the player choose which category to play.
