# Day 6 Project: Age Calculator

## Your Mission

Build a program that takes a person's birthdate and tells them how long they have been alive, in years, months, days, hours, minutes and seconds.

## What You Will Practice

- Working with dates using Python's `datetime` module
- Turning text into a date with `strptime()` and a date into text with `strftime()`
- Subtracting dates to get a length of time
- `while` loops with `continue` and `break`
- Formatting large numbers with commas

## How the Program Works

1. Ask for a birthdate in the format `MM/DD/YYYY`, or `q` to quit.
2. If the user types `q`, end the program.
3. If the date is in the wrong format, show an error and ask again.
4. If the date is in the future, show an error and ask again.
5. Otherwise, print how long the person has been alive in:
   - Years
   - Months
   - Days
   - Hours
   - Minutes
   - Seconds
6. Ask for another birthdate.

### Example Output

```
Enter your birthdate (MM/DD/YYYY) or 'q' to quit: 07/04/2000

If you were born on July 04, 2000, you have lived:
Total Years: 26
Total Months: 317
Total Days: 9,650
Total Hours: 231,612
Total Minutes: 13,896,720
Total Seconds: 833,803,200
```

(Your numbers will be different, because they depend on today's date and time.)

## Project Files

Create a folder called `day006` with one file, `main.py`.

## Step-by-Step Guide

### Step 1: Read the date
Import `datetime` from the `datetime` module. Turn the user's text into a date with:

```python
datetime.strptime(birth_input, "%m/%d/%Y")
```

If the text doesn't match the format, this raises a `ValueError`. Catch it, show an error message, and use `continue` to ask again.

### Step 2: Check for the future
Get the current date and time with `datetime.now()`. If the birthdate is later than now, show an error and ask again.

### Step 3: Days, hours, minutes and seconds
Subtracting two dates gives you a **timedelta**. Use its `.days` and `.total_seconds()` to work out the totals.

*Hint:* There are 3,600 seconds in an hour and 60 in a minute. Use `//` to divide without leftovers.

### Step 4: Years and months
Work these out from the year, month and day numbers. Be careful: if the person's birthday hasn't happened yet this year, they are one year younger than `this year − birth year`. Handle months the same way.

### Step 5: Print the results
Use `strftime("%B %d, %Y")` to show the birthdate nicely (e.g. `July 04, 2000`). Use `{number:,}` in an f-string to add commas to big numbers.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] A wrong format (like `2000-07-04` or `hello`) shows an error and asks again
- [ ] A future date shows an error and asks again
- [ ] Typing `q` ends the program
- [ ] The years are correct for someone whose birthday is later this year
- [ ] Large numbers have commas

## Bonus Challenges

1. **Next birthday.** Tell the user how many days until their next birthday.
2. **Day of the week.** Tell the user which day of the week they were born on (hint: `%A`).
3. **Milestones.** Tell the user the date they will turn 1,000,000,000 seconds old.
