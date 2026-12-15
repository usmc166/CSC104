def payment_periods(years):
    """Convert a loan term in whole years to monthly payment periods.

    Input: years, a positive whole number representing years.
    Calculation: multiply years by 12 months per year.
    Return: the number of monthly payment periods.
    Example: payment_periods(5) returns 60.
    """
    return years * 12


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage rate to a monthly decimal rate.

    Input: annual_rate_percent, an annual interest rate as a percentage.
    Calculation: divide by 100 to convert to a decimal, then divide
    by 12 to convert the annual rate to a monthly rate.
    Return: the unrounded monthly decimal interest rate.
    Example: monthly_interest_rate(6) returns 0.005.
    """
    return (annual_rate_percent / 100) / 12
# LOAN NARRATIVE ANALYSIS
#
# Data nouns:
# borrower, loan amount, dollars, annual interest rate, percentage,
# term, years, monthly payment, monthly periods, monthly interest rate
#
# Action verbs:
# calculate, return, obtain, request, display, repay
#
# STRUCTURED ENGLISH
#
# HELPER 1:
# Receive the number of whole years.
# Multiply years by 12.
# Return the number of monthly payment periods.
#
# HELPER 2:
# Receive the annual percentage interest rate.
# Divide by 100 to convert the percentage to a decimal.
# Divide by 12 to convert the annual decimal rate to a monthly rate.
# Return the monthly decimal interest rate.
#
# LOAN CALCULATION:
# Receive the loan amount, annual percentage rate, and years.
# Call payment_periods and store its result as n.
# Call monthly_interest_rate and store its result as r.
# Apply the monthly loan payment formula.
# Return the unrounded monthly payment.
#
# INPUT AND DISPLAY:
# Ask the user for the loan amount.
# Convert the input to float.
# Ask for the annual percentage and convert it to float.
# Ask for whole years and convert it to int.
# Call monthly_loan_payment.
# Display the returned payment rounded to two decimal places.
# ACTUAL COPILOT PROMPT:
# Implement monthly_loan_payment from my docstring. Call the two existing
# helpers payment_periods and monthly_interest_rate and store their returned
# results as n and r. Apply the supplied formula
# P * r / (1 - (1 + r) ** (-n)) and return the unrounded payment.
# Do not add input, printing, conditions, validation, or loops.
# Explain the order of the function calls and when control returns to the caller.
# ACTUAL COPILOT PROMPT:
# Implement monthly_loan_payment from my docstring. Call the two existing
# helpers payment_periods and monthly_interest_rate and store their returned
# results as n and r. Apply the supplied formula
# P * r / (1 - (1 + r) ** (-n)) and return the unrounded payment.
# Do not add input, printing, conditions, validation, or loops.
# Explain the order of the function calls and when control returns to the caller.
#
# COPILOT NOTE:
# I accepted the helper calls, formula, and return statement because
# they follow the supplied design. The function first obtains n and r,
# calculates the payment, and returns the unrounded result.
def monthly_loan_payment(loan_amount, annual_rate_percent, years):
    """Calculate the monthly payment required to repay a loan.

    Input:
    loan_amount is the principal in dollars.
    annual_rate_percent is the nominal annual interest rate as a percentage.
    years is the positive whole-number loan term in years.

    Assumptions:
    The annual rate is fixed, interest compounds monthly, payments occur
    at the end of each month, and there are no fees.

    Return:
    The unrounded monthly loan payment in dollars.

    Example:
    monthly_loan_payment(12000, 6, 5) is about 231.99 when displayed.
    """
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    payment = loan_amount * r / (1 - (1 + r) ** (-n))
    return payment
loan_amount = float(input("Enter loan amount: "))
annual_rate_percent = float(input("Enter annual interest rate percent: "))
years = int(input("Enter loan term in whole years: "))

payment = monthly_loan_payment(loan_amount, annual_rate_percent, years)

print(f"Monthly loan payment: ${payment:.2f}")
# TRACE OF FIRST LOAN TEST
#
# The user enters 12000, 6, and 5 as input strings.
# float converts 12000 to 12000.0.
# float converts 6 to 6.0.
# int converts 5 to the integer 5.
#
# monthly_loan_payment receives these values.
# payment_periods(5) returns 60, which is stored in n.
# monthly_interest_rate(6.0) returns 0.005, which is stored in r.
# The loan formula uses the principal, n, and r to calculate the
# unrounded monthly payment.
# monthly_loan_payment returns that result to the calling code.
# The print statement formats the returned value to two decimal places,
# displaying $231.99.
#
# WHY DOUBLING THE PRINCIPAL DOUBLES THE PAYMENT:
#
# If the interest rate and term remain unchanged, r and n remain unchanged.
# The loan amount P is multiplied by the same remaining part of the formula.
# Therefore, changing P from 12000 to 24000 doubles the unrounded payment.