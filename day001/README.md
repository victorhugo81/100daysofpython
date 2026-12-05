# Day 1 Project: Tip Calculator

## Your Mission

Build a calculator that works out how much each person should pay when a group splits a restaurant bill, including the tip.

## What You Will Practice

- **Data types:** strings, integers (`int`) and decimals (`float`)
- **Converting** user input from text into numbers
- **Math operators:** `+`, `*`, `/`
- **Formatting** numbers to two decimal places
- Catching bad input with `try` / `except`

## How the Program Works

1. Show a welcome message.
2. Ask for the total bill.
3. Ask what percentage tip to give (for example 10, 12 or 15).
4. Ask how many people are splitting the bill.
5. Print how much each person should pay, rounded to two decimal places.

### Example Output

```
Welcome to the tip calculator!
What was the total bill?
$124.56
What percentage tip would you like to give? 10, 12, or 15?
12
How many people to split the bill?
7
Each person should pay: $19.93
```

## Project Files

Create a folder called `day001` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Get the inputs
Ask the three questions with `input()`. Remember that `input()` always gives you a **string**. Convert the bill to a `float` and the tip and number of people to `int`.

### Step 2: Do the math
- Tip amount = bill × (tip ÷ 100)
- Total = bill + tip amount
- Per person = total ÷ number of people

Check your math with the example above: $124.56 with a 12% tip split 7 ways is $19.93 each.

### Step 3: Format the answer
Print the result with exactly two decimal places.

*Hint:* In an f-string, `{amount:.2f}` shows a number with two decimal places.

### Step 4: Handle bad input
Write a function `get_number(prompt, number_type, minimum)` that keeps asking until the user types a valid number that is at least `minimum`.
- Use `try` / `except ValueError` to catch input like `abc`.
- The number of people must be at least 1, so the program never divides by zero.

### Step 5: Use a `main()` function
Put the program inside `main()` and end the file with `if __name__ == "__main__": main()`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] The example above gives $19.93
- [ ] The answer always shows two decimal places
- [ ] Typing letters instead of a number asks again instead of crashing
- [ ] Typing `0` people asks again instead of crashing

## Bonus Challenges

1. **Show the tip.** Also print the tip amount and the total bill.
2. **Custom split.** Let the user choose to split evenly or enter each person's share.
3. **Round up.** Show how much each person pays if everyone rounds up to the nearest dollar.
