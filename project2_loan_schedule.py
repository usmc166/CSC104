"""
CSC104 - Project 2: Loan Repayment Schedule (with Extra Credit File Export)

=============================================================================
PLANNING & FLOW DESIGN (STRUCTURED ENGLISH)
=============================================================================

Program Control Flow:
  START
  REPEAT FOREVER:
      DISPLAY menu:
          Loan Application
          1. Calculate monthly payment
          2. Display loan schedule
          3. Quit
      READ raw menu choice string via get_menu_choice()

      IF choice == "3":
          PRINT goodbye message
          BREAK loop (exit cleanly)
      ELSE IF choice == "1":
          PROMPT and validate positive loan amount (retry until >= $0.01 after cent rounding)
          PROMPT and validate positive annual rate % (retry until > 0)
          PROMPT and validate positive whole years (retry until whole number > 0, convert to int)
          CALCULATE monthly payment via monthly_loan_payment()
          DISPLAY formatted monthly payment
      ELSE IF choice == "2":
          PROMPT and validate positive loan amount (retry until >= $0.01 after cent rounding)
          PROMPT and validate positive annual rate % (retry until > 0)
          PROMPT and validate positive whole years (retry until whole number > 0, convert to int)
          BUILD schedule rows via build_schedule()
          IF rows is empty ([]):
              EXPLAIN that rounded payment is too small to reduce principal
          ELSE:
              DISPLAY formatted schedule table, total paid, and total interest
              OFFER extra-credit file export:
                  IF user chooses to save:
                      PROMPT for filename
                      CALL save_schedule(rows, filename) (never overwrite existing files)
      ELSE:
          PRINT clear message explaining that the choice is unknown and list valid options (1, 2, 3)
  END REPEAT
  END

Actual Main Copilot Prompt & Verification Note:
  Prompt:
    "Write build_schedule(amount, annual_rate_percent, years),
    format_schedule_row(row), display_schedule(rows), and save_schedule(rows,
    filename) in Python following strict cent-rounding rules: round initial
    amount and regular monthly payment to 2 decimals once; each month compute
    interest = round(beginning * monthly_rate, 2) and amount_owed =
    round(beginning + interest, 2); on the final period or when regular_payment
    >= amount_owed, set payment = amount_owed, principal = beginning, and
    ending = 0.00; return [] if regular_payment <= first-month interest."
  What I Checked & Changed:
    - Verified that on the final period (number == periods), setting
      payment = amount_owed and principal = beginning guarantees ending == 0.00
      even when floating-point rounding would otherwise leave a 1-cent residual.
    - Verified both acceptance cases: $1,000 @ 12% for 1 yr produces final
      payment $88.84, total paid $1,066.19, total interest $66.19; $12,000 @
      6% for 5 yrs produces final payment $232.24, total paid $13,919.65, and
      total interest $1,919.65.
    - Confirmed save_schedule uses open(filename, 'x', encoding='utf-8') and
      catches FileExistsError so existing files are never overwritten.
=============================================================================
"""


# ---------------------------------------------------------------------------
# Supplied / Reused Input & Formula Functions
# ---------------------------------------------------------------------------

def get_menu_choice():
    """No arguments. Display menu and return raw choice as str; main handles unknown choices."""
    print("\nLoan Application")
    print("1. Calculate monthly payment")
    print("2. Display loan schedule")
    print("3. Quit")
    return input("Enter choice (1-3): ").strip()


def get_positive_number(prompt):
    """Input: prompt text. Retry nonpositive numeric entries; return a positive float."""
    while True:
        value = float(input(prompt))
        if value > 0:
            return value
        print("Invalid input: please enter a number greater than 0.")


def get_valid_loan_amount():
    """Prompt until loan amount is positive and at least $0.01 after cent rounding."""
    while True:
        raw_amount = get_positive_number("Enter loan amount ($): ")
        rounded_amount = round(raw_amount, 2)
        if rounded_amount >= 0.01:
            return rounded_amount
        print("Invalid input: loan amount must be at least $0.01 after rounding to cents.")


def get_valid_years():
    """No arguments. Retry until positive whole years; return int. Assumes finite numeric text."""
    while True:
        years_input = float(input("Enter loan term in whole years: "))
        if years_input > 0 and years_input % 1 == 0:
            return int(years_input)
        print("Invalid input: years must be a positive whole number (e.g., 1, 5, 30).")


def monthly_loan_payment(amount, rate, years):
    """Require positive amount/rate and positive integer years. Return unrounded monthly payment."""
    if amount <= 0 or rate <= 0 or not isinstance(years, int) or isinstance(years, bool) or years <= 0:
        raise ValueError("Amount and rate must be positive, and years must be a positive integer.")
    monthly_rate = rate / 100.0 / 12.0
    periods = years * 12
    return amount * (monthly_rate / (1.0 - (1.0 + monthly_rate) ** (-periods)))


# ---------------------------------------------------------------------------
# New Required Schedule Functions
# ---------------------------------------------------------------------------

def build_schedule(amount, annual_rate_percent, years):
    """
    Require amount >= 0.01, positive rate, positive integer years.
    Return a list of row dictionaries using the cent-rounding policy.
    Return [] if rounded payment cannot reduce principal.
    No input, printing, or files.
    """
    if (amount is None or annual_rate_percent is None
            or not isinstance(years, int) or isinstance(years, bool)):
        return []

    beginning = round(float(amount), 2)
    if beginning < 0.01 or annual_rate_percent <= 0 or years <= 0:
        return []

    regular_payment = round(monthly_loan_payment(beginning, annual_rate_percent, years), 2)
    monthly_rate = annual_rate_percent / 100.0 / 12.0
    periods = years * 12

    first_interest = round(beginning * monthly_rate, 2)
    if regular_payment <= first_interest:
        return []

    rows = []
    number = 1

    while number <= periods and beginning > 0:
        interest = round(beginning * monthly_rate, 2)
        amount_owed = round(beginning + interest, 2)

        if number == periods or regular_payment >= amount_owed:
            payment = amount_owed
            principal = beginning
            ending = 0.00
        else:
            payment = regular_payment
            principal = round(payment - interest, 2)
            ending = round(beginning - principal, 2)

        row = {
            "number": number,
            "beginning": beginning,
            "payment": payment,
            "interest": interest,
            "principal": principal,
            "ending": ending,
        }
        rows.append(row)

        beginning = ending
        number += 1

    return rows


def get_schedule_header():
    """Return formatted column headings and separator line matching column widths."""
    header = (
        f"{'No.':>4}"
        f"{'Beginning':>12}"
        f"{'Payment':>12}"
        f"{'Interest':>12}"
        f"{'Principal':>12}"
        f"{'Ending':>12}"
    )
    divider = "-" * len(header)
    return f"{header}\n{divider}"


def format_schedule_row(row):
    """
    Require the six numeric row fields.
    Return one aligned str: number width 4; each money value width 12,
    comma separators, 2 decimals. Do not print.
    """
    return (
        f"{row['number']:>4}"
        f"{row['beginning']:>12,.2f}"
        f"{row['payment']:>12,.2f}"
        f"{row['interest']:>12,.2f}"
        f"{row['principal']:>12,.2f}"
        f"{row['ending']:>12,.2f}"
    )


def display_schedule(rows):
    """
    Require a nonempty list from build_schedule.
    Print headings, all rows, total paid and total interest.
    Return None; do not change rows.
    """
    if not rows:
        return None

    print()
    print(get_schedule_header())

    total_paid = 0.0
    total_interest = 0.0

    for row in rows:
        print(format_schedule_row(row))
        total_paid = round(total_paid + row["payment"], 2)
        total_interest = round(total_interest + row["interest"], 2)

    print("-" * 64)
    print(f"Total paid:     ${total_paid:,.2f}")
    print(f"Total interest: ${total_interest:,.2f}")
    return None


# ---------------------------------------------------------------------------
# Extra Credit: Save Schedule to New UTF-8 Text File
# ---------------------------------------------------------------------------

def save_schedule(rows, filename):
    """
    Write valid nonempty rows to a new UTF-8 text file.
    Return True on success. If the file exists, explain
    and return False without overwriting it.
    """
    if not rows or not filename or not filename.strip():
        print("Cannot save: schedule is empty or filename is blank.")
        return False

    try:
        with open(filename, "x", encoding="utf-8") as out_file:
            out_file.write(get_schedule_header() + "\n")
            total_paid = 0.0
            total_interest = 0.0
            for row in rows:
                out_file.write(format_schedule_row(row) + "\n")
                total_paid = round(total_paid + row["payment"], 2)
                total_interest = round(total_interest + row["interest"], 2)
            out_file.write("-" * 64 + "\n")
            out_file.write(f"Total paid:     ${total_paid:,.2f}\n")
            out_file.write(f"Total interest: ${total_interest:,.2f}\n")
        return True
    except FileExistsError:
        print(f"File '{filename}' already exists. Existing file was NOT overwritten.")
        return False


# ---------------------------------------------------------------------------
# Main Menu Driver
# ---------------------------------------------------------------------------

def main():
    """No arguments; return None. Coordinate menu, fresh validated inputs, calculation, and display."""
    while True:
        choice = get_menu_choice()

        if choice == "3":
            print("Goodbye.")
            break
        elif choice == "1":
            amount = get_valid_loan_amount()
            rate = get_positive_number("Enter annual interest rate (%): ")
            years = get_valid_years()
            payment = round(monthly_loan_payment(amount, rate, years), 2)
            print(f"Monthly payment: ${payment:,.2f}")
        elif choice == "2":
            amount = get_valid_loan_amount()
            rate = get_positive_number("Enter annual interest rate (%): ")
            years = get_valid_years()
            rows = build_schedule(amount, rate, years)

            if not rows:
                print("Unable to build schedule: the rounded monthly payment is not greater "
                      "than the first month's interest, so the principal cannot decrease.")
            else:
                display_schedule(rows)
                save_choice = input("\nSave this schedule to a text file? (y/n): ").strip().lower()
                if save_choice == "y":
                    filename = input("Enter new filename (e.g., schedule_1000.txt): ").strip()
                    if save_schedule(rows, filename):
                        print(f"Schedule successfully saved to '{filename}'.")
        else:
            print(f"Unknown choice '{choice}'. Please enter 1, 2, or 3.")

    return None


if __name__ == "__main__":
    main()