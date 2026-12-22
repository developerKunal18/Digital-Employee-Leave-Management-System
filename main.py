from employee_manager import (
    add_employee,
    get_employees,
    find_employee,
    update_employee,
    deactivate_employee
)

from leave_manager import (
    request_leave,
    get_leaves,
    approve_leave,
    reject_leave,
    cancel_leave,
    get_employee_leave_history,
    get_pending_leaves,
    get_leave_summary
)

from report_manager import (
    export_employee_report,
    export_leave_report
)


def line():
    print("-" * 65)


def show_employees():
    employees = get_employees()

    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        line()
        print("Employee ID :", employee["employee_id"])
        print("Name        :", employee["name"])
        print("Department  :", employee["department"])
        print("Email       :", employee["email"])
        print("Leave Balance:", employee["leave_balance"])
        print("Active      :", employee["active"])


def show_leaves(leaves):
    if not leaves:
        print("No leave records found.")
        return

    for leave in leaves:
        line()
        print("Leave ID   :", leave["leave_id"])
        print("Employee ID:", leave["employee_id"])
        print("Type       :", leave["leave_type"])
        print("Start Date :", leave["start_date"])
        print("End Date   :", leave["end_date"])
        print("Days       :", leave["days"])
        print("Reason     :", leave["reason"])
        print("Status     :", leave["status"])
        print("Comment    :", leave["admin_comment"])


def main():

    while True:

        print("\n" + "=" * 65)
        print("       DIGITAL EMPLOYEE LEAVE MANAGEMENT SYSTEM")
        print("=" * 65)

        print("""
1. Add Employee
2. View Employees
3. Update Employee
4. Deactivate Employee
5. Apply for Leave
6. View All Leave Requests
7. View Pending Requests
8. Approve Leave
9. Reject Leave
10. Cancel Leave
11. View Employee Leave History
12. View Leave Summary
13. Export Employee Report
14. Export Leave Report
0. Exit
""")

        choice = input("Enter choice: ").strip()

        try:

            if choice == "1":

                employee = add_employee(
                    input("Employee name: "),
                    input("Department: "),
                    input("Email: "),
                    input("Annual leave balance: ")
                )

                print("Employee added successfully!")
                print("Employee ID:", employee["employee_id"])

            elif choice == "2":
                show_employees()

            elif choice == "3":

                employee_id = input("Employee ID: ").upper()

                if not find_employee(employee_id):
                    raise ValueError("Employee not found.")

                print("Leave blank to keep the existing value.")

                employee = update_employee(
                    employee_id,
                    name=input("New name: ") or None,
                    department=input("New department: ") or None,
                    email=input("New email: ") or None,
                    leave_balance=input("New leave balance: ") or None
                )

                print("Updated:", employee["name"])

            elif choice == "4":

                employee_id = input("Employee ID: ")
                deactivate_employee(employee_id)

                print("Employee deactivated.")

            elif choice == "5":

                leave = request_leave(
                    input("Employee ID: "),
                    input("Leave type: "),
                    input("Start date (YYYY-MM-DD): "),
                    input("End date (YYYY-MM-DD): "),
                    input("Reason: ")
                )

                print("Leave request submitted!")
                print("Leave ID:", leave["leave_id"])

            elif choice == "6":
                show_leaves(get_leaves())

            elif choice == "7":
                show_leaves(get_pending_leaves())

            elif choice == "8":

                leave_id = input("Leave ID: ")
                comment = input("Admin comment: ")

                approve_leave(leave_id, comment)
                print("Leave approved successfully.")

            elif choice == "9":

                leave_id = input("Leave ID: ")
                comment = input("Reason for rejection: ")

                reject_leave(leave_id, comment)
                print("Leave rejected.")

            elif choice == "10":

                leave_id = input("Leave ID: ")
                cancel_leave(leave_id)

                print("Leave cancelled.")

            elif choice == "11":

                employee_id = input("Employee ID: ")

                show_leaves(
                    get_employee_leave_history(employee_id)
                )

            elif choice == "12":

                summary = get_leave_summary()

                line()

                for key, value in summary.items():
                    print(f"{key.replace('_', ' ').title()}: {value}")

                line()

            elif choice == "13":

                path = export_employee_report()
                print("Employee report exported:", path)

            elif choice == "14":

                path = export_leave_report()
                print("Leave report exported:", path)

            elif choice == "0":

                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice.")

        except (ValueError, KeyError) as error:
            print("Error:", error)

        except OSError as error:
            print("File operation failed:", error)


if __name__ == "__main__":
    main()
