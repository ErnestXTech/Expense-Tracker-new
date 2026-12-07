import re

fileName = "expense.txt"


def add_expense():
    details = input("Enter your expense details: ").strip()

    if not details:
        print("Expense details cannot be empty.")
        return

    if "|" in details:
        print("Expense details cannot contain the | symbol.")
        return

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        date = input("Enter expense date (YYYY-MM-DD): ").strip()


        # date = input("Enter expense date: ").strip()

        if not date:
            print("Date cannot and must not be empty.")
            return

        with open(fileName, "a", encoding="utf-8") as file:
            file.write(f"{details}|{amount:.2f}|{date}\n")

        print("Expense added successfully.")

    except ValueError:
        print("Invalid amount or date. Use a number and YYYY-M-D.")

    except OSError as error:
        print("Unable to save expense:", error)


def view_expenses():
    try:
        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()

        if not records:
            print(" no expenses to display.")
            return

        print("\n==== ALL EXPENSES ==========")

        for index, record in enumerate(records, start=1):
            try:
                details, amount, date = record.strip().rsplit("|", 2)

                if not date:
                    print("Invalid expense date.")
                    continue
                amount = float(amount)

                print(f"{index}. Details: {details}")
                print(f"   Amount: {amount:.2f}")
                print(f"   Date: {date}")
                print("----------------------------------")

            except ValueError:
                print(f"{index}. Invalid expense record.")

    except FileNotFoundError:
        print("No expense file exists yet. Add an expense first.")

    except OSError as error:
        print("Unable to read expenses:", error)


def total_expenses():
    try:
        total = 0.0
        count = 0

        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()

        for record in records:
            try:
                details, amount, date = record.strip().rsplit("|", 2)

                if not date:
                    print("Skipping an expense with no date.")
                    continue

                amount = float(amount)

                total += amount
                count += 1

            except ValueError:
                print("Skipping an invalid expense record.")

        print(f"\nTotal amount spent: {total:.2f}")
        print(f"Valid expenses counted: {count}")

    except FileNotFoundError:
        print("No expenses found. Add an expense first.")

    except OSError as error:
        print("Unable to calculate total:", error)


def delete_expense():
    try:
        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()

        if not records:
            print("There are no expenses to delete.")
            return

        print("\n========== DELETE EXPENSE ==========")

        for index, record in enumerate(records, start=1):
            try:
                details, amount, date = record.strip().rsplit("|", 2)
                print(f"{index}. {details} | {amount} | {date}")

            except ValueError:
                print(f"{index}. Invalid expense record")

        try:
            choice = int(input("Enter the expense number to delete: "))

            if not 1 <= choice <= len(records):
                print("Invalid expense number.")
                return

        except ValueError:
            print("Please enter a valid whole number.")
            return

        confirm = input("Are you sure you want to delete this expense? (yes/no): ")

        if confirm.strip().lower() != "yes":
            print("Deletion cancelled.")
            return

        deleted_record = records.pop(choice - 1)

        with open(fileName, "w", encoding="utf-8") as file:
            file.writelines(records)

        print("Expense deleted successfully.")
        print("Deleted record:", deleted_record.strip())

    except FileNotFoundError:
        print("No expense file exists yet.")

    except OSError as error:
        print("Unable to delete expense:", error)


while True:
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Calculate total expenses")
    print("4. Delete an expense")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        print("Expense Tracker closed.")
        break

    else:
        print("Invalid choice. Choose an option from 1 to 5.")
