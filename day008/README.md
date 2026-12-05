# Day 8 Project: Caesar Cipher

## Your Mission

Build a program that turns messages into secret code and back again using the **Caesar cipher**, one of the oldest codes in history. Each letter is shifted a set number of places along the alphabet. With a shift of 3, `a` becomes `d`, `b` becomes `e`, and `z` wraps around to `c`.

## What You Will Practice

- Writing functions that take **parameters**
- Calling functions with **keyword arguments**
- Finding an item's position in a list with `.index()`
- Wrapping around the end of a list with the **modulo** operator (`%`)
- Looping until the user chooses to stop

## How the Program Works

1. Show a logo.
2. Ask whether to **encode** (type `1`) or **decode** (type `2`). Ask again until the answer is valid.
3. Ask for the message.
4. Ask for the shift number. Ask again until it is a whole number.
5. Print the encoded or decoded message.
   - Letters are shifted.
   - Spaces, numbers and punctuation stay the same.
6. Ask whether to go again. Type `n` to quit.

### Example Output

```
Type '1' to encode, type '2' to decode: 1
Type your message: hello world
Type the shift number: 3
Here is your secret message encoded result: khoor zruog

Type 'y' if you want to go again. Otherwise, type 'n': y
Type '1' to encode, type '2' to decode: 2
Type your message: khoor zruog
Type the shift number: 3
Here is your secret message decoded result: hello world
```

## Project Files

Create a folder called `day008` with two files:

| File | What goes in it |
|------|-----------------|
| `art.py` | A variable named `LOGO` with ASCII art for your program |
| `main.py` | The cipher program |

## Step-by-Step Guide

### Step 1: The alphabet
Make a list called `alphabet` with the 26 lowercase letters.

### Step 2: Write the cipher function
Write a function with three parameters:

```python
def plain2cipher(original_text, shift_amount, encode_or_decode):
```

For each letter in the message:
- If it is not in `alphabet`, add it to the result unchanged.
- Otherwise, find its position with `alphabet.index(letter)`, add the shift, and add the new letter to the result.

### Step 3: Wrap around
What happens when you shift `z` by 3? Position 25 + 3 = 28, but the list only goes up to 25. Use `% len(alphabet)` to wrap back to the start.

*Hint:* `28 % 26` is `2`, which is the letter `c`.

### Step 4: Decoding
Decoding is just encoding with the shift going the other way. If the user chose decode, multiply the shift by `-1`.

### Step 5: Validate the input
Keep asking until the user types `1` or `2`. Use `try` / `except ValueError` to keep asking until the shift is a whole number.

### Step 6: Go again
Wrap the program in a loop that ends when the user types `n`. Call your function using keyword arguments, for example `plain2cipher(original_text=text, shift_amount=shift, encode_or_decode=direction)`.

## Before You Submit: Checklist

- [ ] The program runs with `python3 main.py` without errors
- [ ] `hello world` with shift 3 encodes to `khoor zruog`
- [ ] Decoding `khoor zruog` with shift 3 gives back `hello world`
- [ ] Letters near the end of the alphabet wrap around (`xyz` with shift 3 gives `abc`)
- [ ] Spaces and punctuation are unchanged
- [ ] A shift bigger than 26 (like 29) still works
- [ ] Invalid choices and non-number shifts ask again

## Bonus Challenges

1. **Keep capitals.** Keep uppercase letters uppercase instead of turning everything lowercase.
2. **Crack the code.** Add an option that prints a message decoded with all 26 shifts, so the user can spot the real one.
3. **Secret files.** Encode the contents of a text file and save the result to a new file.
