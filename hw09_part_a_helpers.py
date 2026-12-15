# CSC104 | Week 9
# Homework Part A: Monthly Payment Helper Functions
#
# NARRATIVE:
# A borrower supplies a loan length as a whole number of years and an
# annual interest rate expressed as a percentage. One helper function
# converts the loan length from years into the total number of monthly
# payment periods. A second helper function changes the annual percentage
# interest rate into a monthly decimal interest rate. Both functions
# return their calculated results so those values can be used later.
#
# NOUNS THAT DESCRIBE DATA:
# borrower, loan term, years, annual interest rate, percentage,
# monthly payment periods, monthly decimal interest rate, result
#
# VERBS THAT DESCRIBE ACTIONS:
# supplies, converts, changes, returns, use
#
# STRUCTURED ENGLISH PLAN:
#
# payment_periods:
# INPUT: loan term in whole years
# CONVERSION: multiply the number of years by 12
# RETURN: number of monthly payment periods
#
# monthly_interest_rate:
# INPUT: annual interest rate expressed as a percentage
# CONVERSION: divide the percentage by 100 to convert it to an annual
# decimal rate, then divide the annual decimal rate by 12
# RETURN: unrounded monthly decimal interest rate
#
# COPILOT PROMPT FOR payment_periods:
# Implement only payment_periods using its header and docstring.
# Use multiplication and return. Do not add input, print, validation,
# conditions, or loops. Explain how the argument becomes the parameter
# and how the answer returns to the caller.
#
# COPILOT NOTE:
# I accepted the multiplication and return statement. Multiplying the
# number of years by 12 correctly converts years to monthly payment
# periods. Returning the result makes it available to the caller.


def payment_periods(years):
    """Convert a loan term in whole years to monthly payment periods.

    Input: years, a positive whole number measured in years.
    Calculation: multiply years by 12 months per year.
    Return: the number of monthly payment periods, measured in months.
    Example: payment_periods(5) returns 60.
    """
    return years * 12


# COPILOT PROMPT FOR monthly_interest_rate:
# Implement only monthly_interest_rate using its header and docstring.
# Divide the annual percentage by 100 to convert the percentage to a
# decimal. Then divide that annual decimal rate by 12 to convert it
# to a monthly decimal rate. Return the unrounded numeric result.
# Do not add input, print, validation, conditions, or loops.
#
# COPILOT NOTE:
# I accepted the two divisions and return statement. Dividing by 100
# converts the percentage into a decimal. Dividing that result by 12
# converts the annual decimal rate into a monthly decimal rate. The
# function returns the result without rounding.


def monthly_interest_rate(annual_rate_percent):
    """Convert an annual percentage rate to a monthly decimal rate.

    Input: annual_rate_percent, an annual interest rate in percent.
    Calculation: divide by 100 to convert the percentage to a decimal,
    then divide by 12 to convert the annual rate to a monthly rate.
    Return: the unrounded monthly decimal interest rate.
    Example: monthly_interest_rate(6) returns 0.005.
    """
    return (annual_rate_percent / 100) / 12


# TESTS
#
# Predicted results before running:
# payment_periods(1) should return 12
# payment_periods(5) should return 60
# payment_periods(10) should return 120
# monthly_interest_rate(6) should return 0.005
# monthly_interest_rate(12) should return 0.01
# monthly_interest_rate(3) should return 0.0025

print("1 year | expected: 12 | actual:", payment_periods(1))
print("5 years | expected: 60 | actual:", payment_periods(5))
print("10 years | expected: 120 | actual:", payment_periods(10))

print("6 percent | expected: 0.005 | actual:",
      monthly_interest_rate(6))
print("12 percent | expected: 0.01 | actual:",
      monthly_interest_rate(12))
print("3 percent | expected: 0.0025 | actual:",
      monthly_interest_rate(3))


# EXPLAIN MY UNDERSTANDING
#
# 1. Why is 0.005 the monthly rate for 6% annually?
#
# The 6% annual interest rate first needs to be converted from a
# percentage to a decimal. Dividing 6 by 100 gives 0.06. This is the
# annual decimal interest rate. There are 12 months in a year, so
# dividing 0.06 by 12 gives 0.005. Therefore, 0.005 is the monthly
# decimal interest rate.
#
# 2. What is the difference between a parameter and an argument in
# payment_periods(5)?
#
# years is the parameter in the definition of payment_periods. It is
# the variable that receives the value when the function is called.
# In payment_periods(5), 5 is the argument because it is the actual
# value being passed into the function. When the function runs, the
# years parameter receives the value 5.
#
# 3. Why must these helpers return rather than only print?
#
# These helper functions need to return their calculated values so
# another function or calculation can use the results later. A return
# statement sends the calculated value back to the caller. A print
# statement only displays information on the screen, so printing alone
# would not provide the result to the caller for later calculations.