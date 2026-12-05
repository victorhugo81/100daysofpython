# Day 4 Project: Password Generator

## Your Mission

Build a program that creates a strong, random password. The user chooses how many letters, symbols and numbers it should have.

## What You Will Practice

- `for` loops with `range()`
- Picking random items with `random.choice()`
- Shuffling a list with `random.shuffle()`
- Building a list and joining it into a string with `"".join()`
- Writing a small function that validates input

## How the Program Works

1. Show a welcome message.
2. Ask how many **letters** the password should have.
3. Ask how many **symbols** (like `!`, `@`, `#`).
4. Ask how many **numbers**.
5. If the user asks for 0 characters in total, tell them the password needs at least one character.
6. Otherwise, build a password with exactly that many of each, in a **random order**, and print it.

### Example Output

```
Welcome to the Python Password Generator!
How many letters would you like in your password? 6
How many symbols would you like? 2
How many numbers would you like? 2
Your password is: r4G!kp@Xa7
```

## Project Files

Create a folder called `day004` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Create the character lists
Make three lists: `letters` (a–z and A–Z), `symbols` and `numbers` (0–9).

### Step 2: Get valid counts
Write a function `get_count(prompt)` that keeps asking until the user types a whole number that is 0 or more, then returns it as an `int`.

*Hint:* `.isdigit()` returns `True` only for text made of digits.

### Step 3: Pick random characters
Start with an empty list called `password_chars`. Use a `for` loop with `range()` for each type of character, adding one `random.choice()` each time through the loop.

### Step 4: Mix them up
If you stop at Step 3, the password always starts with letters and ends with numbers. That makes it easier to guess. Use `random.shuffle()` to mix up the list.

### Step 5: Make the password
Turn the list into a single string with `"".join(password_chars)` and print it.

### Step 6: Use a `main()` function
Put the program inside `main()` and end the file with `if __name__ == "__main__": main()`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] The password has exactly the number of letters, symbols and numbers asked for
- [ ] The characters are in a random order (run it several times to check)
- [ ] Typing `abc` or `-3` asks again instead of crashing
- [ ] Asking for 0 of everything shows a helpful message

## Bonus Challenges

1. **Strength meter.** Print `Weak`, `Medium` or `Strong` based on the password's length.
2. **Several at once.** Ask how many passwords to make and print them all.
3. **No look-alikes.** Leave out characters that are easy to confuse, like `l`, `1`, `O` and `0`.
