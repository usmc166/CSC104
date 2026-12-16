"""
CSC104 - Week 10 Homework: Validation for Loan and Savings Functions

--- STEP 1: NARRATIVE & PARSING ---
Narrative: A user supplies a loan amount or savings goal, an annual interest rate as a percentage, 
and a term in years. Before calling a payment function, check that the amount and rate are positive 
and the years are positive and whole. When a value fails, display a clear message describing the first 
problem and skip that calculation. When all values pass, calculate and display the monthly amount.

Nouns (Data):
- user
- loan amount / savings goal (dollars)
- annual interest rate (percentage)
- term (years)
- payment function
- clear message (first problem)
- monthly amount (dollars and cents)

Verbs (Actions):
- supplies
- calling
- check
- fails
- display
- skip
- pass
- calculate

Structured English Plan:
1. Input Conversion:
   - Read amount (or goal), annual percentage rate, and years as strings using `input()`.
   - Convert all three inputs using `float()` so fractional years (like 2.5) are preserved for inspection before converting to `int`.

2. Validation (Boolean Helper Functions):
   - `is_positive_amount(amount)`: Use `if/else` to return `True` if `amount > 0`, otherwise `False`.
   - `is_positive_rate(annual_rate_percent)`: Use `if/else` to return `True` if `annual_rate_percent > 0`, otherwise `False`.
   - `is_valid_years(years)`: Use `if/elif/else` to return `False` if `years <= 0`, `False` if `years % 1 != 0` (fractional), and `True` otherwise.

3. Gate & Calculation (`if/elif/else` chain):
   - Check `not is_positive_amount(...)` first; if failed, print an amount/goal error message and skip calculation.
   - Check `not is_positive_rate(...)` second; if failed, print a rate error message and skip calculation.
   - Check `not is_valid_years(...)` third; if failed, print a years error message and skip calculation.
   - In the final `else` branch (all checks passed), convert `years` to `int(years)`, call the payment calculator (which uses the existing helpers), and display the result formatted to two decimal places.

--- STEP 2: COPILOT PROMPTS & NOTES ---
Prompt 1 (`is_positive_amount`):
"Implement is_positive_amount from my header and docstring. Use if/else to return True if amount 
is greater than zero and False otherwise. Assume finite numeric input. Do not print, request input, 
use loops, or raise exceptions."
Note 1: Accepted the `if amount > 0: return True` / `else: return False` structure. Confirmed actual Boolean return values.

Prompt 2 (`is_positive_rate`):
"Implement is_positive_rate from my header and docstring. Use if/else to return True if 
annual_rate_percent is greater than zero and False otherwise. Assume finite numeric input. 
Do not print, request input, use loops, or raise exceptions."
Note 2: Accepted the `if annual_rate_percent > 0: return True` / `else: return False` structure.

Prompt 3 (`is_valid_years`):
"Implement is_valid_years from my header and docstring. Use if/elif/else to reject nonpositive years, 
then fractional years using years % 1, and return True only when both requirements pass. Assume finite 
numeric input. Do not print, request input, use loops, or raise exceptions. Explain each path."
Note 3: Accepted the `if years <= 0:` / `elif years % 1 != 0:` / `else:` chain. Verified that 0, negative numbers, and floats like 2.5 return `False`.
"""


# ==========================================
# EXISTING HELPERS & CALCULATORS (WEEK 9)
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


def monthly_savings_payment(savings_goal, annual_rate_percent, years):
    """Calculate the equal monthly deposit required to reach a future savings goal."""
    n = payment_periods(years)
    r = monthly_interest_rate(annual_rate_percent)
    deposit = savings_goal * r / ((1 + r) ** n - 1)
    return deposit


# ==========================================
# NEW BOOLEAN VALIDATORS (WEEK 10)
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
# STEP 3A: DIRECT VALIDATOR TESTS (10 TESTS)
# ==========================================

print("=== DIRECT VALIDATOR TESTS ===")
print("is_positive_amount(12000) | expected: True  | actual:", is_positive_amount(12000))
print("is_positive_amount(0)     | expected: False | actual:", is_positive_amount(0))
print("is_positive_amount(-100)  | expected: False | actual:", is_positive_amount(-100))

print("is_positive_rate(6)       | expected: True  | actual:", is_positive_rate(6))
print("is_positive_rate(0)       | expected: False | actual:", is_positive_rate(0))
print("is_positive_rate(-1)      | expected: False | actual:", is_positive_rate(-1))

print("is_valid_years(5)         | expected: True  | actual:", is_valid_years(5))
print("is_valid_years(0)         | expected: False | actual:", is_valid_years(0))
print("is_valid_years(-2)        | expected: False | actual:", is_valid_years(-2))
print("is_valid_years(2.5)       | expected: False | actual:", is_valid_years(2.5))


# ==========================================
# STEP 3B: PROTECTED LOAN INPUT SECTION
# ==========================================

print("\n=== LOAN PAYMENT CALCULATOR ===")
loan_amount = float(input("Enter loan amount in dollars: "))
loan_rate = float(input("Enter annual interest rate (percent): "))
loan_years = float(input("Enter loan term in whole years: "))

if not is_positive_amount(loan_amount):
    print("Error: Loan amount must be greater than zero. Calculation skipped.")
elif not is_positive_rate(loan_rate):
    print("Error: Annual interest rate must be greater than zero. Calculation skipped.")
elif not is_valid_years(loan_years):
    print("Error: Loan term must be a positive whole number of years. Calculation skipped.")
else:
    whole_loan_years = int(loan_years)
    loan_result = monthly_loan_payment(loan_amount, loan_rate, whole_loan_years)
    print(f"Monthly payment: ${loan_result:.2f}")


# ==========================================
# STEP 3C: PROTECTED SAVINGS INPUT SECTION
# ==========================================

print("\n=== SAVINGS GOAL CALCULATOR ===")
savings_goal = float(input("Enter savings goal in dollars: "))
savings_rate = float(input("Enter annual interest rate (percent): "))
savings_years = float(input("Enter savings term in whole years: "))

if not is_positive_amount(savings_goal):
    print("Error: Savings goal must be greater than zero. Calculation skipped.")
elif not is_positive_rate(savings_rate):
    print("Error: Annual interest rate must be greater than zero. Calculation skipped.")
elif not is_valid_years(savings_years):
    print("Error: Savings term must be a positive whole number of years. Calculation skipped.")
else:
    whole_savings_years = int(savings_years)
    savings_result = monthly_savings_payment(savings_goal, savings_rate, whole_savings_years)
    print(f"Monthly savings deposit: ${savings_result:.2f}")


"""
--- REQUIRED EXPLANATIONS ---

1. Why does positive 2.5 years still fail the contract?
The input contract for `payment_periods(years)` and both payment functions strictly requires positive 
whole-number years (representing full annual cycles of 12 monthly payments). Although 2.5 is greater than 
zero, `2.5 % 1` equals `0.5` (a nonzero remainder), which fails the whole-number check in `is_valid_years`. 
Reading the input with `float()` first lets us catch `2.5` instead of silently truncating it to `2` with `int()`.

2. Why does `else` mean "all checks passed" in this gate?
In an `if / elif / elif / else` chain, Python evaluates each condition strictly in order from top to bottom 
and executes only the first branch whose condition is True. Control reaches the final `else` branch if and 
only if `not is_positive_amount(...)`, `not is_positive_rate(...)`, and `not is_valid_years(...)` were all 
False—meaning every single validator returned True.

3. Why would zero years be unsafe for the original formulas?
If `years` were `0`, `payment_periods(0)` would return `n = 0`. In both the loan formula (`1 - (1 + r) ** 0`) 
and the savings formula (`(1 + r) ** 0 - 1`), raising `(1 + r)` to the power of `0` equals `1`, making the 
denominator `1 - 1 = 0`. Dividing by zero crashes the program with a `ZeroDivisionError`.
"""