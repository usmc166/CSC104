"""
CSC104 - Week 12 Homework: Repeating Loan Menu

--- STEP 1: MENU PLAN & STRUCTURED FLOW ---
Menu Plan:
1. Initialize `choice = ""` before entering the main menu `while` loop.
2. Repeat `while choice != "3":`
   - Display the three menu options:
     1. Calculate a monthly loan payment
     2. Display payment numbers for a loan term
     3. Quit
   - Read `choice = input("Enter your choice (1, 2, or 3): ")` as text.
   - Branch with `if / elif / else`:
     * `if choice == "1":` (Calculate Monthly Loan Payment)
       - Enter validation loop for loan amount (`while not is_positive_amount(amount):` retry until > 0).
       - Enter validation loop for annual interest rate (`while not is_positive_rate(rate):` retry until > 0).
       - Enter validation loop for years (`while not is_valid_years(years_float):` retry until > 0 and whole; then convert to `int`).
       - Call `monthly_loan_payment(amount, rate, years)` and print formatted to two decimal places.
       - Return to top of menu loop.
     * `elif choice == "2":` (Display Payment Numbers)
       - Enter validation loop for years (`while not is_valid_years(years_float):` retry until > 0 and whole; then convert to `int`).
       - Compute `number_of_payments = payment_periods(years)`.
       - Use `for payment_number in range(1, number_of_payments + 1):` to print `Payment 1` through `Payment N`.
       - Return to top of menu loop.
     * `elif choice == "3":` (Quit)
       - Print goodbye message; loop condition `choice != "3"` becomes False and program exits cleanly.
     * `else:` (Unknown Menu Choice)
       - Explain that the choice was invalid and let the loop redisplay the menu.

--- SOURCE & COPILOT NOTE ---
Source Note: Reused `payment_periods`, `monthly_interest_rate`, `monthly_loan_payment`, and the three 
Boolean validators (`is_positive_amount`, `is_positive_rate`, `is_valid_years`) from my Week 10 homework.
Copilot Use: I wrote the function headers and docstrings first, predicted the loop bounds and retry 
conditions, and used Copilot to draft the `while` input-validation helper functions and `for` loop 
range structure, verifying each branch against the test table before keeping the code.
"""


# ==========================================
# EXISTING HELPERS & CALCULATOR (WEEKS 9-10)
# ==========================================

def payment_periods(years):
    """Convert a term in positive whole years into the total number of monthly periods."""
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert a positive annual interest rate percentage into a monthly decimal rate."""
    return (annual_rate_percent / 100) / 12


def monthly_loan_payment(loan_amount, annual_rate_percent, years):
    """Calculate the fixed monthly payment required to repay a loan."""
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    payment = loan_amount * r / (1 - (1 + r) ** (-n))
    return payment


# ==========================================
# EXISTING BOOLEAN VALIDATORS (WEEK 10)
# ==========================================

def is_positive_amount(amount):
    """Return True if a numeric amount is greater than zero."""
    if amount > 0:
        return True
    else:
        return False


def is_positive_rate(annual_rate_percent):
    """Return True if a numeric annual percentage is above zero."""
    if annual_rate_percent > 0:
        return True
    else:
        return False


def is_valid_years(years):
    """Return True if numeric years are positive and whole."""
    if years <= 0:
        return False
    elif years % 1 != 0:
        return False
    else:
        return True


# ==========================================
# INPUT RETRY HELPERS (WEEK 12)
# ==========================================

def get_valid_loan_amount():
    """Prompt until the user enters a loan amount greater than zero."""
    amount = float(input("Enter loan amount in dollars: "))
    while not is_positive_amount(amount):
        print("Invalid amount. Loan amount must be greater than zero.")
        amount = float(input("Enter loan amount in dollars: "))
    return amount


def get_valid_annual_rate():
    """Prompt until the user enters an annual interest rate greater than zero."""
    rate = float(input("Enter annual interest rate (percent): "))
    while not is_positive_rate(rate):
        print("Invalid rate. Annual interest rate must be greater than zero.")
        rate = float(input("Enter annual interest rate (percent): "))
    return rate


def get_valid_whole_years():
    """Prompt until the user enters positive whole years, then return as an integer."""
    years_float = float(input("Enter loan term in whole years: "))
    while not is_valid_years(years_float):
        if years_float <= 0:
            print("Invalid term. Years must be greater than zero.")
        else:
            print("Invalid term. Years must be a whole number (no decimals).")
        years_float = float(input("Enter loan term in whole years: "))
    return int(years_float)


# ==========================================
# OPTION ACTIONS & MAIN MENU LOOP
# ==========================================

def run_loan_calculation():
    """Collect validated inputs and display the fixed monthly loan payment."""
    amount = get_valid_loan_amount()
    rate = get_valid_annual_rate()
    years = get_valid_whole_years()
    payment = monthly_loan_payment(amount, rate, years)
    print(f"Monthly payment: ${payment:.2f}")


def display_payment_numbers():
    """Collect validated whole years and print every monthly payment label."""
    years = get_valid_whole_years()
    number_of_payments = payment_periods(years)
    for payment_number in range(1, number_of_payments + 1):
        print(f"Payment {payment_number}")


def main():
    """Run the repeating loan calculator menu until the user selects Quit."""
    choice = ""
    while choice != "3":
        print("\nLoan Calculator")
        print("1. Calculate a monthly loan payment")
        print("2. Display payment numbers for a loan term")
        print("3. Quit")
        choice = input("Choose an option (1, 2, or 3): ")

        if choice == "1":
            run_loan_calculation()
        elif choice == "2":
            display_payment_numbers()
        elif choice == "3":
            print("Goodbye! Thanks for using the Loan Calculator.")
        else:
            print(f"'{choice}' is not a valid option. Please enter 1, 2, or 3.")


main()


"""
--- STEP 6: CONCEPTUAL EXPLANATIONS ---

1. Why does the menu use `while`?
A `while` loop repeats an unknown number of times until a stopping condition is reached (`choice == "3"`). 
Because we cannot know in advance how many calculations, payment schedules, or mistyped choices a user 
will make before choosing to quit, an indefinite condition-controlled `while` loop is the right structure.

2. Why do payment labels use `for`?
Once the user supplies a valid integer number of years, the total number of monthly payments 
(`years * 12`) is known in advance. A `for` loop with `range()` is designed for definite iteration 
over a known sequence of numbers, stepping cleanly from 1 through the final payment without needing 
a manual counter variable.

3. Why is the `range()` stop one greater than the final payment number?
In Python, `range(start, stop)` includes `start` and stops immediately before `stop` (half-open interval). 
For a 1-year loan (`12` payments), starting at `1` requires a `stop` value of `12 + 1 = 13` so that `12` 
is included and `Payment 1` through `Payment 12` are all printed.
"""