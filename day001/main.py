# ======================
# Project Name: Day 1 - Tip Calculator
# Section: Beginner Python Projects
# Description: Understanding data types and manipulate strings in Python to perform calculations based on user input.
# ======================

def get_number(prompt, number_type, minimum):
    """Keeps asking until the user enters a number of the given type that is >= minimum."""
    while True:
        try:
            value = number_type(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if value < minimum:
            print(f"Please enter a number of at least {minimum}.")
            continue
        return value


def main():
    print("Welcome to the tip calculator!")

    # Get user input for bill total, tip percentage, and number of people
    sub_total = get_number("What was the total bill?\n$", float, 0)
    tip = get_number("What percentage tip would you like to give? 10, 12, or 15?\n", int, 0)
    people = get_number("How many people to split the bill?\n", int, 1)

    # Calculate the total bill including tip and how much each person should pay
    tip_amount = sub_total * (tip / 100)
    total_bill = sub_total + tip_amount
    pay_per_person = total_bill / people

    print(f"Each person should pay: ${pay_per_person:.2f}")


# Run the main function when the script is executed
if __name__ == "__main__":
    main()