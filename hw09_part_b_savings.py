"""
CSC104 - Week 9 Homework Part B (Stage 2 - Weekend Extension): Monthly Savings Goal

--- STEP 1: SAVINGS NARRATIVE & PARSING ---
Savings narrative: A saver starts with no money in an account and wants to reach a savings goal. 
Given the goal in dollars, an annual interest rate as a percentage, and a term in whole years, 
calculate and return the equal monthly deposit needed to reach the goal. Deposits occur at the 
end of each month. Reuse the existing helpers for monthly periods and the monthly decimal rate. 
Let the calling code request the values and display the monthly deposit in dollars and cents.

Nouns (Data):
- saver
- account (no starting money / $0 balance)
- savings goal (dollars)
- annual interest rate (percentage)
- term (whole years)
- equal monthly deposit (dollars and cents)
- monthly periods
- monthly decimal rate

Verbs (Actions):
- starts
- reach
- calculate
- return
- occur
- reuse
- request
- display

Structured English Plan:
1. Helper Functions (reused unchanged from Part A):
   - `payment_periods(years)`: Multiply whole years by 12 to return total monthly periods (`n`).
   - `monthly_interest_rate(annual_rate_percent)`: Divide percentage by 100, then by 12 to return monthly decimal rate (`r`).

2. Coordinating Savings Calculation (`monthly_savings_payment`):
   - Inputs: `savings_goal` (dollars), `annual_rate_percent` (percentage), `years` (whole years).
   - Call `payment_periods(years)` and store as `n`.
   - Call `monthly_interest_rate(annual_rate_percent)` and store as `r`.
   - Compute `deposit = savings_goal * r / ((1 + r) ** n - 1)`.
   - Return the unrounded `deposit`.

3. Input and Display (Calling Code):
   - Prompt the user for savings goal (float), annual interest rate percentage (float), and term in whole years (int).
   - Call `monthly_savings_payment` with the user's inputs.
   - Format and display the answer labeled "Monthly savings deposit" to two decimal places.

--- STEP 2: COPILOT PROMPT & NOTES ---
Prompt used:
"Implement monthly_savings_payment from my docstring using the existing helpers and the 
supplied savings formula. Assume zero starting balance and deposits at month end. Return 
an unrounded number. Keep input and printing outside the function. Explain how this 
calculation differs from the loan calculation."

Note on what was accepted/changed:
Accepted the implementation using `G * r / ((1 + r) ** n - 1)`. Double-checked the denominator 
parentheses so that `1` is subtracted after raising `(1 + r)` to the positive power `n` (unlike 
the loan formula, which uses `-n` and subtracts from `1`).
"""


def payment_periods(years):
    """Convert a term in whole years into the total number of monthly periods.

    Args:
        years (int): The length of the savings period in whole years.

    Returns:
        int: The total number of monthly periods (months).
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


def monthly_savings_payment(savings_goal, annual_rate_percent, years):
    """Calculate the equal monthly deposit required to reach a future savings goal.

    Args:
        savings_goal (float): Target savings amount in dollars (positive).
        annual_rate_percent (float): Nominal annual interest rate as a percentage (e.g., 6 for 6%).
        years (int): Savings timeframe in whole years (positive).

    Assumptions:
        Zero starting balance, fixed nominal annual rate, monthly compounding, deposits at month end, no fees.

    Returns:
        float: Unrounded monthly deposit amount in dollars.

    Example:
        >>> round(monthly_savings_payment(12000, 6, 5), 2)
        171.99
    """
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    deposit = savings_goal * r / ((1 + r) ** n - 1)
    return deposit


# --- CALLING CODE: INPUT & DISPLAY ---
goal_input = float(input("Enter savings goal in dollars: "))
rate_input = float(input("Enter annual interest rate (percent): "))
years_input = int(input("Enter term in whole years: "))

result = monthly_savings_payment(goal_input, rate_input, years_input)
print(f"Monthly savings deposit: ${result:.2f}")


"""
--- STEP 3: EXPLAIN & CHECK ---

1. Why is the required deposit ($171.99) less than $200/month for a $12,000 goal over 60 months?
Without interest (0%), reaching $12,000 in 60 months would require contributing the full principal out of 
pocket ($12,000 / 60 = $200.00 per month). With a 6% annual rate (0.5% monthly), earlier deposits earn 
compound interest every month. That accumulated interest supplies the remaining ~$1,680.60 needed to 
reach $12,000, reducing the out-of-pocket monthly deposit to $171.99.

2. What code was reused vs. what calculation changed?
- Reused: Both helper functions (`payment_periods` and `monthly_interest_rate`) were reused without any 
  changes because time-to-months and percent-to-monthly-decimal conversions are identical.
- Changed: The coordinating function changed from `monthly_loan_payment` (amortizing a present debt using 
  `1 - (1 + r) ** (-n)`) to `monthly_savings_payment` (compounding a future balance using `(1 + r) ** n - 1`).

3. Why does a function return a number instead of printing it?
Returning a numeric value decouples calculation from presentation. It allows helper functions to pass exact 
unrounded values (`60` and `0.005`) into a coordinating function, and lets the calling code decide how to 
format and display the final number (such as rounding to two decimal places with `$`) without corrupting 
intermediate math.

4. How the tests support the result:
Running the three test cases confirms both unit accuracy and linear scaling:
- $12,000 at 6% for 5 years outputs `$171.99`.
- Doubling the goal to $24,000 at the same rate and term exactly doubles the deposit to `$343.99`.
- $10,000 at 12% for 1 year outputs `$788.49` (less than the $833.33/month needed without interest).
"""