"""
CSC104 - Week 9 Homework Part B (Stage 1): Monthly Loan Payment

--- STEP 1: LOAN NARRATIVE & PARSING ---
Loan narrative: A borrower wants to know the monthly payment needed to repay a loan. Given the 
loan amount in dollars, the annual interest rate as a percentage, and the term in whole years, 
calculate and return the monthly payment. Use support functions to obtain the number of monthly 
periods and the monthly decimal interest rate. Let the calling code request the values and 
display the payment in dollars and cents.

Nouns (Data):
- borrower
- monthly payment (dollars and cents)
- loan amount (dollars)
- annual interest rate (percentage)
- term (whole years)
- number of monthly periods
- monthly decimal interest rate

Verbs (Actions):
- wants to know
- repay
- calculate
- return
- obtain
- request
- display

Structured English Plan:
1. Helper Functions (reused from Part A):
   - `payment_periods(years)`: Multiply whole years by 12 to return total monthly periods (`n`).
   - `monthly_interest_rate(annual_rate_percent)`: Divide percentage by 100, then by 12 to return monthly decimal rate (`r`).

2. Coordinating Payment Calculation (`monthly_loan_payment`):
   - Inputs: `loan_amount` (dollars), `annual_rate_percent` (percentage), `years` (whole years).
   - Call `payment_periods(years)` and store as `n`.
   - Call `monthly_interest_rate(annual_rate_percent)` and store as `r`.
   - Compute `payment = loan_amount * r / (1 - (1 + r) ** (-n))`.
   - Return the unrounded `payment`.

3. Input and Display (Calling Code):
   - Prompt the user for loan amount (float), annual interest rate percentage (float), and term in whole years (int).
   - Call `monthly_loan_payment` with the user's inputs.
   - Format and display the returned payment to two decimal places with a dollar sign.

--- STEP 2: COPILOT PROMPT & NOTES ---
Prompt used:
"Implement monthly_loan_payment from my docstring. Call the two existing helpers and store 
their results as n and r. Apply the supplied loan formula and return the unrounded payment. 
Do not add input, printing, conditions, or loops. Explain the order of the calls and when 
control returns to the caller."

Note on what was accepted/changed:
Accepted the suggested implementation. Verified that `payment_periods` and `monthly_interest_rate` 
are called first to assign `n` and `r`, parentheses around `(1 - (1 + r) ** (-n))` match order of 
operations, and the unrounded float is returned without internal print statements.
"""


def payment_periods(years):
    """Convert a loan term in whole years into the total number of monthly payment periods.

    Args:
        years (int): The length of the loan in whole years.

    Returns:
        int: The total number of monthly payment periods (months).
    """
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual interest rate percentage into a monthly decimal interest rate.

    Args:
        annual_rate_percent (int or float): The annual interest rate as a percentage (e.g., 6 for 6%).

    Returns:
        float: The unrounded monthly interest rate as a decimal.
    """
    return (annual_rate_percent / 100) / 12


def monthly_loan_payment(loan_amount, annual_rate_percent, years):
    """Calculate the fixed monthly payment required to repay a loan.

    Args:
        loan_amount (float): Principal loan amount in dollars (positive).
        annual_rate_percent (float): Nominal annual interest rate as a percentage (e.g., 6 for 6%).
        years (int): Loan term in whole years (positive).

    Assumptions:
        Fixed nominal annual rate, monthly compounding, payments at month end, no fees.

    Returns:
        float: Unrounded monthly payment amount in dollars.

    Example:
        >>> round(monthly_loan_payment(12000, 6, 5), 2)
        231.99
    """
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    payment = loan_amount * r / (1 - (1 + r) ** (-n))
    return payment


# --- CALLING CODE: INPUT & DISPLAY ---
loan_input = float(input("Enter loan amount in dollars: "))
rate_input = float(input("Enter annual interest rate (percent): "))
years_input = int(input("Enter loan term in whole years: "))

result = monthly_loan_payment(loan_input, rate_input, years_input)
print(f"Monthly payment: ${result:.2f}")


"""
--- STEP 3: TRACE & EXPLANATION ---

1. Execution Trace for Case 1 ($12,000, 6%, 5 years):
- Input strings: `input()` reads `"12000"`, `"6"`, and `"5"` from the user.
- Numeric conversion: `float("12000")` -> `12000.0`, `float("6")` -> `6.0`, `int("5")` -> `5`.
- Coordinating function call: `monthly_loan_payment(12000.0, 6.0, 5)` begins execution.
- Helper 1: Calls `payment_periods(5)`, which computes `5 * 12` and returns `60` to `n`.
- Helper 2: Calls `monthly_interest_rate(6.0)`, which computes `(6.0 / 100) / 12` and returns `0.005` to `r`.
- Formula evaluation: Computes `12000.0 * 0.005 / (1 - (1 + 0.005) ** (-60))` = `60.0 / 0.258627804...` = `231.9936183...`.
- Return & print: `monthly_loan_payment` returns `231.9936183...` into `result`. `print(f"Monthly payment: ${result:.2f}")` formats it to two decimal places and outputs `Monthly payment: $231.99`.

2. Why doubling the principal doubles the unrounded payment when rate and term stay fixed:
In the formula `P * r / (1 - (1 + r) ** (-n))`, the principal `P` is a direct linear multiplier in the numerator. 
When `r` (0.005) and `n` (60) remain constant, the entire factor `r / (1 - (1 + r) ** (-n))` stays unchanged. 
Multiplying `P` by 2 therefore multiplies the exact unrounded output by 2 (`231.9936... * 2 = 463.9872...`, which rounds to `$463.99`).
"""