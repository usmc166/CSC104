# ==============================================================================
# CSC104 | Week 9 | Homework Part A: Monthly Payment Helper Functions
# File: payment_helper_functions.py
# ==============================================================================

# ------------------------------------------------------------------------------
# STEP 1: SPECIFY THE TASK
# ------------------------------------------------------------------------------
# Narrative:
# "A borrower provides a loan term in whole years and an annual interest rate
# written as a percentage. Create one function that converts the years into
# the number of monthly payment periods. Create a second function that converts
# the annual percentage into a monthly decimal interest rate. Each function must
# return its result so another function can use it."
#
# Narrative Parsing:
# - Nouns (Data): loan term, whole years, annual interest rate, percentage,
#   number of monthly payment periods, annual percentage, monthly decimal
#   interest rate, result.
# - Verbs (Actions): provides, create, converts, return, use.
#
# Structured English Plan:
#
# Helper 1: payment_periods
# - Input data: years (integer representing the loan term in whole years).
# - Conversion: Multiply years by 12 to find the total number of months.
# - Returned result: Total number of monthly payment periods (integer).
#
# Helper 2: monthly_interest_rate
# - Input data: annual_rate_percent (number representing the annual rate as a %).
# - Conversion: Divide annual_rate_percent by 100 to convert to an annual
#   decimal, then divide that decimal by 12 to get the monthly decimal rate.
# - Returned result: Unrounded monthly decimal interest rate (float).


# ------------------------------------------------------------------------------
# STEP 2: DOCUMENT AND IMPLEMENT
# ------------------------------------------------------------------------------

def payment_periods(years):
    """Convert a loan term in whole years into total monthly payment periods.

    Args:
        years (int): The length of the loan in whole years.

    Returns:
        int: The total number of monthly payment periods (months).

    Example:
        >>> payment_periods(5)
        60
    """
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage interest rate into a monthly decimal rate.

    Args:
        annual_rate_percent (float or int): The annual interest rate as a
            percentage (e.g., 6 for 6%).

    Returns:
        float: The unrounded monthly interest rate in decimal form.

    Example:
        >>> monthly_interest_rate(6)
        0.005
    """
    annual_decimal = annual_rate_percent / 100
    return annual_decimal / 12


# ------------------------------------------------------------------------------
# STEP 3: VERIFY THE HELPERS
# ------------------------------------------------------------------------------

print("--- Testing payment_periods ---")
print("1 year   | expected: 12     | actual:", payment_periods(1))
print("5 years  | expected: 60     | actual:", payment_periods(5))
print("10 years | expected: 120    | actual:", payment_periods(10))

print("\n--- Testing monthly_interest_rate ---")
print("6%       | expected: 0.005  | actual:", monthly_interest_rate(6))
print("12%      | expected: 0.01   | actual:", monthly_interest_rate(12))
print("3%       | expected: 0.0025 | actual:", monthly_interest_rate(3))


# ------------------------------------------------------------------------------
# EXPLAIN YOUR UNDERSTANDING
# ------------------------------------------------------------------------------
# 1. Why is 0.005 the monthly rate for 6% annually?
#    A percentage means "per 100," so 6% is converted to an annual decimal by
#    dividing by 100 (6 / 100 = 0.06). Because there are 12 months in a year,
#    that annual decimal rate is divided by 12 to find the rate for a single
#    month (0.06 / 12 = 0.005).
#
# 2. What is the difference between a parameter and an argument in payment_periods(5)?
#    - The parameter is `years` inside the function definition
#      `def payment_periods(years):`. It acts as a placeholder variable waiting
#      to receive a value.
#    - The argument is `5` inside the function call `payment_periods(5)`. It is
#      the actual value passed into the function when it runs, which gets
#      assigned to the `years` parameter.
#
# 3. Why must these helpers return rather than only print?
#    `print()` only displays text on the screen for a human to read; it gives
#    nothing back to the program (`None`). `return` sends the calculated numeric
#    result back to the caller so it can be stored in a variable or passed
#    directly into the main monthly payment formula in Part B.


# ------------------------------------------------------------------------------
# COPILOT PROMPT LOG (STEP 4 REQUIREMENT)
# ------------------------------------------------------------------------------
# Prompt 1 (payment_periods):
# "Implement only payment_periods using its header and docstring. Use
# multiplication and return. Do not add input, print, validation, or loops.
# Explain how the argument becomes the parameter and how the answer returns to
# the caller."
# -> Note: Accepted the clean `return years * 12` implementation. No changes needed.
#
# Prompt 2 (monthly_interest_rate):
# "Implement only monthly_interest_rate using its header and docstring. First
# divide the percentage by 100 to get an annual decimal, then divide by 12
# for the monthly rate. Return the unrounded numeric result. Do not add input,
# print, validation, or loops."
# -> Note: Accepted the two-step division (`annual_decimal = annual_rate_percent / 100`
#    followed by `return annual_decimal / 12`) because separating the steps makes
#    the math easy to read and verify.