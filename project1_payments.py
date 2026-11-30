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

--- OPTION 6: Zero Interest Loan ---
Plain-English Narrative:
  Extend the standard monthly loan payment calculator so it supports 0% APR
  promotional loans alongside standard positive-interest loans. When the annual
  interest rate is 0%, divide the loan principal evenly across all monthly
  periods. When the interest rate is positive, apply the standard compound
  annuity payment formula.

Input Data & Actions:
  - Input 1: principal (float, USD) -> Valid range: > 0
  - Input 2: annual_rate_percent (float, %) -> Valid range: >= 0 (updated contract)
  - Input 3: years (int, whole years) -> Valid range: > 0 and whole number
  - Action: Validate inputs using updated nonnegative rate validator; if rate
            is 0, return principal / (years * 12); else compute standard
            amortized monthly payment; return rounded float (or None if invalid).

Structured English:
  IF principal <= 0 OR annual_rate_percent < 0 OR years <= 0 OR years is not whole:
      RETURN None
  total_months = years * 12
  IF annual_rate_percent == 0:
      payment = principal / total_months
  ELSE:
      monthly_rate = (annual_rate_percent / 100.0) / 12.0
      payment = principal * (monthly_rate / (1.0 - (1.0 + monthly_rate) ** (-total_months)))
  RETURN round(payment, 2)

Actual Copilot Prompt Used:
  "Write a Python function calculate_loan_with_zero_option(principal,
  annual_rate_percent, years) that accepts a positive principal, a nonnegative
  annual rate (including 0), and positive whole years. Return None on invalid
  inputs without using exceptions. If annual_rate_percent == 0, return
  principal / (years * 12) rounded to 2 decimals; otherwise use the standard
  monthly loan payment formula."
=============================================================================
"""


# ---------------------------------------------------------------------------
# Base Homework Validators & Helpers
# ---------------------------------------------------------------------------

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


def is_valid_zero_option_rate(annual_rate_percent):
    """Option 6 updated rate validator: allows zero or positive interest rate."""
    return is_nonnegative_number(annual_rate_percent)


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


# ---------------------------------------------------------------------------
# Extension 2 (Option 6): Zero Interest Loan
# ---------------------------------------------------------------------------

def calculate_loan_with_zero_option(principal, annual_rate_percent, years):
    """
    Calculate monthly loan payment supporting both 0% and positive APRs.

    Inputs & Valid Ranges:
        principal (float): Loan amount in USD; must be > 0.
        annual_rate_percent (float): Annual interest rate in %; must be >= 0.
        years (int | float): Loan term in whole years; must be > 0 and whole.

    Boundary Rules:
        - annual_rate_percent == 0: Monthly payment = principal / (years * 12).
        - annual_rate_percent > 0: Standard amortized monthly payment formula.

    Returns:
        float or None: Monthly payment rounded to 2 decimal places on valid
                       inputs, or None when validation fails (never mixes
                       error strings into numeric return values).
    """
    if not is_positive_number(principal):
        return None
    elif not is_valid_zero_option_rate(annual_rate_percent):
        return None
    elif not is_positive_whole_number(years):
        return None

    months = int(years * 12)

    if annual_rate_percent == 0:
        payment = principal / months
    else:
        monthly_rate = (annual_rate_percent / 100.0) / 12.0
        payment = principal * (monthly_rate / (1.0 - (1.0 + monthly_rate) ** (-months)))

    return round(payment, 2)


# ---------------------------------------------------------------------------
# Calling Code: Labeled Verification Tests
# ---------------------------------------------------------------------------

def run_option2_test(label, required_payment, amount_paid, expected):
    """Run and print a labeled test case for Option 2."""
    actual = check_payment_amount(required_payment, amount_paid)
    print(f"[{label}] Required=${required_payment}, Paid=${amount_paid}")
    print(f"   Expected: {expected}")
    print(f"   Actual  : {actual}")


def run_option6_test(label, principal, rate, years, expected):
    """Run and print a labeled test case for Option 6."""
    actual = calculate_loan_with_zero_option(principal, rate, years)
    if actual is None:
        actual_display = "INVALID INPUT (calculation skipped)"
    else:
        actual_display = f"${actual:.2f}"
    print(f"[{label}] Principal=${principal}, Rate={rate}%, Years={years}")
    print(f"   Expected: {expected} | Actual: {actual_display}")


def run_all_tests():
    """Execute all starting boundary tests and invalid input cases."""
    print("============================================================")
    print("OPTION 2 TESTS: PAYMENT AMOUNT CHECK")
    print("============================================================")
    run_option2_test("Valid - Underpayment (Shortage)", 250, 200, "Shortage of $50.00")
    run_option2_test("Valid - Exact Payment Boundary", 250, 250, "Exact payment of $250.00")
    run_option2_test("Valid - Overpayment (Extra)", 250, 300, "Extra amount of $50.00")
    run_option2_test("Valid - Zero Paid Edge Case", 250, 0, "Shortage of $250.00")
    run_option2_test("Invalid - Negative Paid (-1)", 250, -1, "Invalid input message")
    run_option2_test("Invalid - Zero Required Payment (0)", 0, 100, "Invalid input message")

    print("\n============================================================")
    print("OPTION 6 TESTS: ZERO INTEREST LOAN")
    print("============================================================")
    run_option6_test("Valid - Zero Rate ($12,000, 5 yrs)", 12000, 0, 5, "$200.00")
    run_option6_test("Valid - Positive Rate ($12,000, 6%, 5 yrs)", 12000, 6, 5, "$231.99")
    run_option6_test("Valid - Zero Rate ($6,000, 5 yrs)", 6000, 0, 5, "$100.00")
    run_option6_test("Invalid - Negative Rate (-2%)", 12000, -2, 5, "INVALID INPUT")
    run_option6_test("Invalid - Zero Principal ($0)", 0, 0, 5, "INVALID INPUT")
    run_option6_test("Invalid - Fractional Years (4.5)", 12000, 0, 4.5, "INVALID INPUT")

    print("\n============================================================")
    print("COMBINED WORKFLOW: OPTION 6 PAYMENT INTO OPTION 2 CHECK")
    print("============================================================")
    monthly_due = calculate_loan_with_zero_option(12000, 6, 5)
    print(f"Calculated Required Payment: ${monthly_due:.2f}")
    print(f"Borrower pays $250.00 -> {check_payment_amount(monthly_due, 250.00)}")


"""
=============================================================================
EXPECTED-VS-ACTUAL TEST NOTES & DECISION PATH EXPLANATIONS
=============================================================================

Option 2 (check_payment_amount):
  - Expected vs Actual:
    * Required=250, Paid=200 -> Expected $50 shortage | Actual: Shortage of $50.00
    * Required=250, Paid=250 -> Expected exact payment | Actual: Exact payment of $250.00
    * Required=250, Paid=300 -> Expected $50 extra | Actual: Extra amount of $50.00
    * Required=250, Paid=0   -> Expected $250 shortage | Actual: Shortage of $250.00
    * Required=250, Paid=-1  -> Expected invalid message | Actual: Invalid input message
    * Required=0, Paid=100   -> Expected invalid message | Actual: Invalid input message
  - Condition & Default Logic:
    * Validation runs first: `not is_positive_number(required_payment)` rejects
      <= 0 required payments; `not is_nonnegative_number(amount_paid)` rejects
      negative payments while permitting $0.00 paid.
    * `if amount_paid < required_payment:` selects the shortage path and
      subtracts `amount_paid` from `required_payment`.
    * `elif amount_paid == required_payment:` selects the exact boundary path.
    * `else:` acts as the default branch when `amount_paid > required_payment`,
      computing the extra amount paid.

Option 6 (calculate_loan_with_zero_option):
  - Expected vs Actual:
    * Principal=12000, Rate=0%, Years=5 -> Expected $200.00 | Actual: $200.00
    * Principal=12000, Rate=6%, Years=5 -> Expected $231.99 | Actual: $231.99
    * Principal=6000,  Rate=0%, Years=5 -> Expected $100.00 | Actual: $100.00
    * Principal=12000, Rate=-2%, Years=5 -> Expected invalid | Actual: None (skipped)
    * Principal=0, Rate=0%, Years=5     -> Expected invalid | Actual: None (skipped)
    * Principal=12000, Rate=0%, Years=4.5 -> Expected invalid | Actual: None (skipped)
  - Condition & Default Logic:
    * Validation uses an `if/elif/elif` guard chain checking positive principal,
      nonnegative rate (`is_valid_zero_option_rate`), and positive whole years.
      Any failure returns `None` immediately so error strings never mix into
      numeric return values.
    * `if annual_rate_percent == 0:` selects the zero-interest branch, avoiding
      division by zero in the annuity formula by dividing `principal / months`.
    * `else:` acts as the default branch for all strictly positive interest
      rates (`annual_rate_percent > 0`), applying the standard loan formula.
=============================================================================
"""

if __name__ == "__main__":
    run_all_tests()