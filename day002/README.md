# Day 2 Project: The Pyramid Escape Room

## Your Mission

Write a text adventure game. The player is trapped inside a pyramid and must make three correct choices in a row to escape and find the treasure. One wrong choice ends the game.

## What You Will Practice

- `if`, `elif` and `else` statements
- **Nested** conditions (an `if` inside another `if`)
- Comparing strings
- Making input case-insensitive with `.lower()`
- Printing multi-line text and ASCII art with triple quotes (`'''`)

## How the Game Works

1. Show a title (ASCII art) and an introduction to the story.
2. **Choice 1 – The Riddle:** Ask the player a riddle.
   - Right answer: a hidden door opens. Go to Choice 2.
   - Wrong answer: the floor collapses. Game over.
3. **Choice 2 – The Path:** Ask the player to go `left` or `right`.
   - `left`: go to Choice 3.
   - Anything else: the player falls into a pit. Game over.
4. **Choice 3 – The Doors:** Ask the player to pick a `red`, `yellow` or `blue` door.
   - One door leads to the treasure. The player wins!
   - The other two doors each lead to a different way of losing.
   - Any other answer ends the game.
5. Show a picture (ASCII art) for winning and for each way of losing.

### Example Riddle

```
I have keys but no locks,
I have space but no room,
You can enter, but you can't go outside.
What am I?
```

(Answer: a keyboard.) You may write your own riddle instead.

### Example Output

```
Your answer: Keyboard

Correct! A hidden door opens.

Inside the chamber you see two paths: left and right.
Which way do you go? (left/right): left

You walk down the left path and find three color doors.
Only one is safe!

Choose a door: red, yellow, or blue: yellow

You found the treasure! You Win!
```

## Project Files

Create a folder called `day002` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Set the scene
Print the title and story introduction. Tell the player that a wrong answer ends the game.

### Step 2: The riddle
Ask the riddle with `input()`. Use `.lower()` so that `Keyboard`, `KEYBOARD` and `keyboard` all count as correct. Use `if` / `else` to decide what happens.

### Step 3: The path
**Inside** the correct-answer branch of Step 2, ask the left/right question. Indent it so it only runs if the riddle was answered correctly.

### Step 4: The doors
**Inside** the `left` branch, ask which door the player picks. Use `if` / `elif` / `elif` / `else` to handle all three colors plus any other answer.

### Step 5: Add the art
Store your ASCII art in variables using triple quotes and print the right one for each ending.

*Hint:* A backslash (`\`) has a special meaning inside a string. Use a raw string (`r'''...'''`) or type `\\` to show one backslash.

### Step 6: Use a `main()` function
Put everything inside `main()` and end the file with `if __name__ == "__main__": main()`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] Answers work in uppercase or lowercase
- [ ] Every possible answer at every choice leads to a message (nothing is left unhandled)
- [ ] There is exactly one way to win
- [ ] Each ending prints its own ASCII art
- [ ] Indentation clearly shows which choice belongs inside which

## Bonus Challenges

1. **More rooms.** Add a fourth decision before the treasure.
2. **Lives.** Give the player 3 lives instead of ending the game on the first mistake.
3. **Trim spaces.** Make `" left "` count as `left` (hint: `.strip()`).
