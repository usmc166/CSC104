"""
CSC104 - Programming Project 1: Two Payment Program Extensions
Base Validated Loan Calculator
"""


def is_positive_number(value):
    """Return True if value is a numeric int or float strictly > 0."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def is_nonnegative_number(value):
    """Return True if value is a numeric int or float >= 0."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0


def is_positive_whole_number(value):
    """Return True if value is a whole number strictly > 0."""
    return is_positive_number(value) and (value % 1 == 0)


def is_valid_base_rate(annual_rate_percent):
    """Original base rate validator: requires strictly positive interest rate."""
    return is_positive_number(annual_rate_percent)


def calculate_base_loan_payment(principal, annual_rate_percent, years):
    """
    Original base loan helper (positive interest rate only).

    Parameters:
        principal (float): Loan principal in USD (> 0).
        annual_rate_percent (float): Annual interest rate in percent (> 0).
        years (int): Loan duration in whole years (> 0).

    Returns:
        float or None: Monthly payment rounded to 2 decimals, or None if invalid.
    """
    if not (is_positive_number(principal)
            and is_valid_base_rate(annual_rate_percent)
            and is_positive_whole_number(years)):
        return None

    months = int(years * 12)
    monthly_rate = (annual_rate_percent / 100.0) / 12.0
    payment = principal * (monthly_rate / (1.0 - (1.0 + monthly_rate) ** (-months)))
    return round(payment, 2)


if __name__ == "__main__":
    print("Base test ($12,000, 6%, 5 yrs):", calculate_base_loan_payment(12000, 6, 5))