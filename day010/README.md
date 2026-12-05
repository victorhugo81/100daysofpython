# Day 10 Project: The Calculator

## Your Mission

Build a calculator that runs in the terminal. It can add, subtract, multiply and divide, and the user can keep calculating with the last answer, start a new calculation, or quit.

## What You Will Practice

- Writing functions that **return** a value
- Storing **functions inside a dictionary**
- Calling a function you looked up from a dictionary
- Using `None` to signal that something went wrong
- Looping until the user chooses to quit

## How the Program Works

1. Show a logo and welcome message.
2. Ask for the first number.
3. Show the operations: `+`, `-`, `*`, `/`.
4. Ask the user to pick one. Ask again if it's not one of the four.
5. Ask for the next number.
6. Show the calculation and the answer, e.g. `12.0 * 3.0 = 36.0`.
   - If the user divides by zero, show an error and ask again.
7. Ask the user to type:
   - `y` to keep going, using the answer as the new first number
   - `n` to clear the screen and start a new calculation
   - `q` to quit

### Example Output

```
What is the first number?: 12
+
-
*
/
Pick an operation: *
What is the next number?: 3
12.0 * 3.0 = 36.0
Type 'y' to continue calculating with 36.0, 'n' to start a new calculation, or 'q' to quit: y
+
-
*
/
Pick an operation: -
What is the next number?: 6
36.0 - 6.0 = 30.0
```

## Project Files

Create a folder called `day010` with two files:

| File | What goes in it |
|------|-----------------|
| `art.py` | A variable named `LOGO` with ASCII art for your calculator |
| `main.py` | The calculator |

## Step-by-Step Guide

### Step 1: Four small functions
Write `addition(n1, n2)`, `subtraction(n1, n2)`, `multiplication(n1, n2)` and `division(n1, n2)`. Each one **returns** its answer.

In `division`, if `n2` is 0, return `None` instead of crashing.

### Step 2: A dictionary of functions
Functions can be stored in a dictionary, just like numbers or strings:

```python
operations = {
    "+": addition,
    "-": subtraction,
    "*": multiplication,
    "/": division,
}
```

Notice there are no `()` after the function names. You are storing the function itself, not calling it.

### Step 3: Get valid numbers
Write a function `get_number(prompt)` that keeps asking until the user types a valid number, and returns it as a `float`.

### Step 4: Do the calculation
Look up the function and call it in one line:

```python
answer = operations[operation_symbol](num1, num2)
```

If `answer` is `None`, show a divide-by-zero error and ask again.

### Step 5: Keep going
Put the calculator in a `while True:` loop.
- On `y`, set `num1 = answer`.
- On `n`, clear the screen and ask for a new first number.
- On `q`, `break`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] All four operations give correct answers
- [ ] Dividing by zero shows an error instead of crashing
- [ ] Invalid numbers and invalid operators ask again
- [ ] `y` continues with the previous answer
- [ ] `n` starts a fresh calculation and `q` quits
- [ ] Each function has a short docstring

## Bonus Challenges

1. **More operations.** Add powers (`**`) and remainders (`%`). You only need a new function and a new dictionary entry.
2. **History.** Keep a list of every calculation and let the user type `h` to see it.
3. **Clean answers.** Show `36` instead of `36.0` when the answer is a whole number.
