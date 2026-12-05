# Day 9 Project: The Secret Auction

## Your Mission

Build a secret auction program. Bidders take turns typing their name and bid on the same computer without seeing each other's bids. When everyone has bid, the program shows all the bids and announces the winner.

## What You Will Practice

- Storing data in a **dictionary** (name → bid)
- Looping over a dictionary to find the largest value
- Sorting a dictionary's items
- Validating names and numbers
- Clearing the screen so bids stay secret

## How the Program Works

1. Show a logo and welcome message.
2. Ask for the bidder's name.
   - It can't be empty.
   - It can only contain letters and spaces.
3. Ask for their bid in whole dollars.
   - It must be a number greater than 0.
4. Save the name and bid.
5. Ask: `Are there any other bidders?` (`y` or `n`)
   - `y`: clear the screen and repeat from step 2.
   - `n`: show the results.
6. **Results:**
   - The total number of bids
   - Every bid, from highest to lowest
   - The winner and their bid

### Example Output

```
************* Auction Results *************
Total bids placed: 3

Name   |  Bid Amount
-------------------------------------------
Maria - $250
Sam - $180
Alex - $95

-------------------------------------------
The winner is Maria with a bid of $250
-------------------------------------------
```

## Project Files

Create a folder called `day009` with two files:

| File | What goes in it |
|------|-----------------|
| `art.py` | A variable named `LOGO` with ASCII art for your auction |
| `main.py` | The auction program |

## Step-by-Step Guide

### Step 1: Store the bids
Create an empty dictionary called `bids`. Each time someone bids, add them with:

```python
bids[name] = price
```

### Step 2: Validate the name
Keep asking until the name is not empty and contains only letters and spaces.

*Hint:* `"Mary Ann".replace(" ", "").isalpha()` is `True`.

### Step 3: Validate the bid
Use `try` / `except ValueError` to make sure the bid is a whole number, and check that it is greater than 0.

### Step 4: Keep the bids secret
After each bidder, if there are more bidders, print lots of blank lines (`print("\n" * 20)`) so the next person can't see the previous bid.

### Step 5: Find the winner
Write a function `find_highest_bidder(bidding_dictionary)` that loops over the dictionary and keeps track of the highest bid and who made it.

### Step 6: Show all the bids
In the same function, print every bid from highest to lowest.

*Hint:* `sorted(bids.items(), key=lambda item: item[1], reverse=True)` gives you a list of `(name, amount)` pairs sorted by amount.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] An empty name, or a name with numbers, asks again
- [ ] A bid of `0`, `-5` or `abc` asks again
- [ ] The screen clears between bidders
- [ ] The total number of bids is correct
- [ ] Bids are listed from highest to lowest
- [ ] The correct winner is announced

## Bonus Challenges

1. **Ties.** If two people bid the same highest amount, announce a tie instead of picking one.
2. **Cents.** Allow bids with cents, like `$12.50`, and show them with two decimal places.
3. **Same name.** If someone types a name that has already bid, ask if they want to change their bid.
