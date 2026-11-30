"""
CSC104 - Programming Project 1: Two Payment Program Extensions
Selected Options:
  - Option 2: Payment amount check (Classification / Message result)
  - Option 6: Zero interest loan (Calculation / Numeric result)

=============================================================================
PLANNING & DESIGN DOCUMENTATION
=============================================================================

--- OPTION 2: Payment Amount Check ---
Plain-English Narrative:
  Compare the dollar amount actually paid by a borrower against their required
  monthly loan payment. Determine whether the borrower underpaid (shortage),
  paid the exact amount due, or overpaid (extra amount), and return a clear
  message stating the outcome and exact dollar difference when applicable.

Input Data & Actions:
  - Input 1: required_payment (float, USD) -> Valid range: > 0
  - Input 2: amount_paid (float, USD) -> Valid range: >= 0
  - Action: Validate both inputs; use an if/elif/else chain to compare
            amount_paid against required_payment; compute the dollar
            difference when not equal; return a formatted message string.

Structured English:
  IF required_payment <= 0:
      RETURN "Invalid input: required payment must be greater than $0."
  ELSE IF amount_paid < 0:
      RETURN "Invalid input: amount paid cannot be negative."
  IF amount_paid < required_payment:
      shortage = round(required_payment - amount_paid, 2)
      RETURN f"Payment shortage of ${shortage:.2f}."
  ELSE IF amount_paid == required_payment:
      RETURN "Exact payment received."
  ELSE:
      extra = round(amount_paid - required_payment, 2)
      RETURN f"Extra payment of ${extra:.2f} applied."

Actual Copilot Prompt Used:
  "Write a Python function check_payment_amount(required_payment, amount_paid)
  with no exceptions or loops. Validate that required_payment > 0 and
  amount_paid >= 0, returning a descriptive error string if invalid. Otherwise
  use if/elif/else to return a message reporting the exact dollar shortage,
  exact payment, or extra amount paid."
=============================================================================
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


# ---------------------------------------------------------------------------
# Extension 1 (Option 2): Payment Amount Check
# ---------------------------------------------------------------------------

def check_payment_amount(required_payment, amount_paid):
    """
    Compare actual amount paid against required monthly payment.

    Inputs & Valid Ranges:
        required_payment (float): Required monthly payment in USD; must be > 0.
        amount_paid (float): Actual payment submitted in USD; must be >= 0.

    Boundary Rules:
        - amount_paid < required_payment: Report exact dollar shortage.
        - amount_paid == required_payment: Report exact payment.
        - amount_paid > required_payment: Report exact extra dollar amount.

    Returns:
        str: Descriptive message including shortage/extra difference, or a
             clear validation error message on invalid input.
    """
    if not is_positive_number(required_payment):
        return "Invalid input: required payment must be positive (> $0.00)."
    elif not is_nonnegative_number(amount_paid):
        return "Invalid input: amount paid must be nonnegative (>= $0.00)."

    if amount_paid < required_payment:
        shortage = round(required_payment - amount_paid, 2)
        return f"Shortage of ${shortage:.2f} (paid ${amount_paid:.2f} of ${required_payment:.2f} required)."
    elif amount_paid == required_payment:
        return f"Exact payment of ${amount_paid:.2f} received."
    else:
        extra = round(amount_paid - required_payment, 2)
        return f"Extra amount of ${extra:.2f} paid (paid ${amount_paid:.2f} vs ${required_payment:.2f} required)."


def run_option2_test(label, required_payment, amount_paid, expected):
    """Run and print a labeled test case for Option 2."""
    actual = check_payment_amount(required_payment, amount_paid)
    print(f"[{label}] Required=${required_payment}, Paid=${amount_paid}")
    print(f"   Expected: {expected}")
    print(f"   Actual  : {actual}")


if __name__ == "__main__":
    print("============================================================")
    print("OPTION 2 TESTS: PAYMENT AMOUNT CHECK")
    print("============================================================")
    run_option2_test("Valid - Underpayment (Shortage)", 250, 200, "Shortage of $50.00")
    run_option2_test("Valid - Exact Payment Boundary", 250, 250, "Exact payment of $250.00")
    run_option2_test("Valid - Overpayment (Extra)", 250, 300, "Extra amount of $50.00")
    run_option2_test("Valid - Zero Paid Edge Case", 250, 0, "Shortage of $250.00")
    run_option2_test("Invalid - Negative Paid (-1)", 250, -1, "Invalid input message")
    run_option2_test("Invalid - Zero Required Payment (0)", 0, 100, "Invalid input message")