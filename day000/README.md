# Day 0 Project: Band Name Generator

## Your Mission

Write a short program that asks the user two questions and combines their answers into a band name.

## What You Will Practice

- Printing messages with `print()`
- Getting text from the user with `input()`
- Storing answers in **variables**
- Joining strings together with `+`

## How the Program Works

1. Show a welcome message.
2. Ask: `Which city did you grow up in?`
3. Ask: `What is the name of a pet?`
4. Print the band name made from the city and the pet's name, with a space between them.

### Example Output

```
Welcome to the Band Name Generator
Which city did you grow up in?
Chicago
What is the name of a pet?
Rex
Your band name could be: Chicago Rex
```

## Project Files

Create a folder called `day000` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Say hello
Use `print()` to show the welcome message. Run your program to make sure it works.

### Step 2: Ask the questions
Use `input()` to ask each question, and store each answer in its own variable, such as `city` and `pet`.

*Hint:* Putting `\n` at the end of a question moves the user's typing onto the next line.

### Step 3: Build the band name
Join the two variables with a space between them and print the result.

### Step 4: Use a `main()` function
Put your code inside a function called `main()` and end the file with:

```python
if __name__ == "__main__":
    main()
```

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] Both questions are asked
- [ ] The band name has a space between the two words
- [ ] Variable names describe what they hold (`city`, not `x`)

## Bonus Challenges

1. **f-strings.** Rewrite the last line using an f-string: `f"Your band name could be: {city} {pet}"`.
2. **Capital letters.** Make the band name look right even if the user types in lowercase (hint: `.title()`).
3. **A third word.** Ask one more question and add it to the band name.
