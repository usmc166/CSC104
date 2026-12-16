import csv
import os

DATA_FILE = "registrations.csv"
CSV_HEADERS = ["contact_name", "ticket_category", "quantity"]
EVENT_CAPACITY = 100
TICKET_PRICES = {
    "student": 5.00,
    "employee": 8.00,
    "guest": 12.00,
}


def calculate_totals(registrations):
    """Return (registration_count, tickets_sold, seats_remaining, revenue)."""
    reg_count = len(registrations)
    tickets_sold = sum(item["quantity"] for item in registrations)
    seats_remaining = EVENT_CAPACITY - tickets_sold
    revenue = sum(
        TICKET_PRICES[item["ticket_category"]] * item["quantity"]
        for item in registrations
    )
    return reg_count, tickets_sold, seats_remaining, revenue


def load_registrations(filename):
    """Load and validate CSV data. Returns list of dicts, or None on error."""
    if not os.path.exists(filename):
        return []

    loaded = []
    cumulative_tickets = 0

    try:
        with open(filename, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != CSV_HEADERS:
                print(
                    f"Startup Error: Invalid CSV header in '{filename}'. "
                    f"Expected {CSV_HEADERS}, found {reader.fieldnames}."
                )
                return None

            for row_num, row in enumerate(reader, start=2):
                if None in row or any(val is None for val in row.values()):
                    print(
                        f"Startup Error: Malformed column count at row {row_num} "
                        f"in '{filename}'."
                    )
                    return None

                raw_name = row["contact_name"]
                if "\n" in raw_name or "\r" in raw_name:
                    print(
                        f"Startup Error: Multiline contact name at row {row_num}."
                    )
                    return None

                name = raw_name.strip()
                if not name:
                    print(
                        f"Startup Error: Blank contact name at row {row_num}."
                    )
                    return None

                category = row["ticket_category"].strip().lower()
                if category not in TICKET_PRICES:
                    print(
                        f"Startup Error: Unknown ticket category '{category}' "
                        f"at row {row_num}."
                    )
                    return None

                qty_str = row["quantity"].strip()
                try:
                    quantity = int(qty_str)
                    if str(quantity) != qty_str and qty_str.lstrip("+") != str(quantity):
                        raise ValueError
                except ValueError:
                    print(
                        f"Startup Error: Invalid integer quantity '{qty_str}' "
                        f"at row {row_num}."
                    )
                    return None

                if quantity <= 0:
                    print(
                        f"Startup Error: Quantity must be greater than zero "
                        f"at row {row_num}."
                    )
                    return None

                cumulative_tickets += quantity
                if cumulative_tickets > EVENT_CAPACITY:
                    print(
                        f"Startup Error: Cumulative tickets ({cumulative_tickets}) "
                        f"exceed event capacity ({EVENT_CAPACITY}) at row {row_num}."
                    )
                    return None

                loaded.append(
                    {
                        "contact_name": name,
                        "ticket_category": category,
                        "quantity": quantity,
                    }
                )

    except (OSError, UnicodeDecodeError, csv.Error) as err:
        print(f"Startup Error: Could not read '{filename}': {err}")
        return None

    return loaded


def save_registrations(filename, registrations):
    """Write all in-memory registrations to CSV with a single header."""
    try:
        with open(filename, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
            writer.writeheader()
            for reg in registrations:
                writer.writerow(reg)
        print(f"Data saved successfully to '{filename}'.")
        return True
    except OSError as err:
        print(f"Save Error: Could not write to '{filename}': {err}")
        print("Your data remains safe in memory.")
        return False


def add_registration(registrations):
    """Prompt staff for a new booking, validate rules, and append if valid."""
    _, _, seats_remaining, _ = calculate_totals(registrations)

    if seats_remaining <= 0:
        print("Event is at full capacity (100/100 tickets sold). Cannot add registrations.")
        return

    raw_name = input("Enter contact name: ")
    if "\n" in raw_name or "\r" in raw_name:
        print("Rejected: Contact name must be single-line text.")
        return

    contact_name = raw_name.strip()
    if not contact_name:
        print("Rejected: Contact name cannot be blank.")
        return

    category = input("Enter ticket category (student, employee, guest): ").strip().lower()
    if category not in TICKET_PRICES:
        print(
            f"Rejected: '{category}' is not a valid category. "
            "Choose student, employee, or guest."
        )
        return

    while True:
        qty_input = input(f"Enter ticket quantity (1-{seats_remaining} available): ").strip()
        try:
            quantity = int(qty_input)
        except ValueError:
            print("Invalid input: Please enter a whole number.")
            continue

        if quantity <= 0:
            print("Invalid input: Ticket quantity must be greater than zero.")
            continue

        break

    if quantity > seats_remaining:
        print(
            f"Rejected: Requested {quantity} tickets, but only {seats_remaining} "
            "seats remain. No records were changed."
        )
        return

    charge = TICKET_PRICES[category] * quantity
    registrations.append(
        {
            "contact_name": contact_name,
            "ticket_category": category,
            "quantity": quantity,
        }
    )
    print(
        f"Added registration for {contact_name} ({quantity} {category} "
        f"ticket(s) - ${charge:.2f})."
    )


def show_registrations(registrations):
    """Display all registrations in aligned columns."""
    if not registrations:
        print("No registrations exist yet.")
        return

    print("\n" + "-" * 68)
    print(f"{'Contact Name':<30} {'Category':<12} {'Quantity':>8} {'Charge':>14}")
    print("-" * 68)

    for reg in registrations:
        name = reg["contact_name"]
        category = reg["ticket_category"]
        qty = reg["quantity"]
        charge = TICKET_PRICES[category] * qty
        print(f"{name:<30} {category:<12} {qty:>8} ${charge:>13.2f}")

    print("-" * 68)


def show_summary(registrations):
    """Display total registration count, tickets sold, seats left, and revenue."""
    reg_count, tickets_sold, seats_remaining, revenue = calculate_totals(registrations)

    print("\n=== Event Summary ===")
    if reg_count == 0:
        print("No registrations exist yet.")
    print(f"Registrations   : {reg_count}")
    print(f"Tickets Sold    : {tickets_sold}")
    print(f"Seats Remaining : {seats_remaining}")
    print(f"Total Revenue   : ${revenue:.2f}")
    print("=====================")


def export_txt_report(registrations):
    """Extra credit: Export a human-readable TXT report without overwriting existing files."""
    filename = input("Enter new .txt report filename (e.g., report.txt): ").strip()
    if not filename:
        print("Export cancelled: Filename cannot be blank.")
        return

    if not filename.lower().endswith(".txt"):
        print("Export cancelled: Filename must end with '.txt'.")
        return

    if os.path.exists(filename):
        print(
            f"Export cancelled: '{filename}' already exists. "
            "Existing files will not be overwritten."
        )
        return

    reg_count, tickets_sold, seats_remaining, revenue = calculate_totals(registrations)

    try:
        with open(filename, mode="w", encoding="utf-8") as report:
            report.write("CAMPUS CLUB EVENT REGISTRATION REPORT\n")
            report.write("=" * 68 + "\n\n")
            report.write("REGISTRATION DETAILS\n")
            report.write("-" * 68 + "\n")

            if not registrations:
                report.write("No registrations recorded.\n")
            else:
                report.write(
                    f"{'Contact Name':<30} {'Category':<12} {'Quantity':>8} {'Charge':>14}\n"
                )
                report.write("-" * 68 + "\n")
                for reg in registrations:
                    charge = TICKET_PRICES[reg["ticket_category"]] * reg["quantity"]
                    report.write(
                        f"{reg['contact_name']:<30} "
                        f"{reg['ticket_category']:<12} "
                        f"{reg['quantity']:>8} "
                        f"${charge:>13.2f}\n"
                    )

            report.write("-" * 68 + "\n\n")
            report.write("EVENT SUMMARY\n")
            report.write(f"Registrations   : {reg_count}\n")
            report.write(f"Tickets Sold    : {tickets_sold}\n")
            report.write(f"Seats Remaining : {seats_remaining}\n")
            report.write(f"Total Revenue   : ${revenue:.2f}\n")

        print(f"Report exported successfully to '{filename}'.")
    except OSError as err:
        print(f"Export Error: Could not write report '{filename}': {err}")


def main():
    registrations = load_registrations(DATA_FILE)
    if registrations is None:
        print("Program stopped to protect existing data file.")
        return

    while True:
        print("\nCampus Event Registration Menu")
        print("1. Add registration")
        print("2. Show registrations")
        print("3. Show event summary")
        print("4. Save data")
        print("5. Save and quit")
        print("6. Export TXT report (Extra Credit)")

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            add_registration(registrations)
        elif choice == "2":
            show_registrations(registrations)
        elif choice == "3":
            show_summary(registrations)
        elif choice == "4":
            save_registrations(DATA_FILE, registrations)
        elif choice == "5":
            if save_registrations(DATA_FILE, registrations):
                print("Goodbye.")
                break
        elif choice == "6":
            export_txt_report(registrations)
        else:
            print(f"Unknown menu choice '{choice}'. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()