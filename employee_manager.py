from uuid import uuid4

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_email,
    validate_leave_balance
)

EMPLOYEE_FILE = "employees.json"


def get_employees():
    return load_data(EMPLOYEE_FILE)


def find_employee(employee_id):
    employee_id = employee_id.upper()

    for employee in get_employees():
        if employee["employee_id"] == employee_id:
            return employee

    return None


def add_employee(name, department, email, leave_balance):
    employees = get_employees()

    email = validate_email(email)

    if any(e["email"] == email for e in employees):
        raise ValueError("Email already exists.")

    employee = {
        "employee_id": "EMP" + str(uuid4())[:6].upper(),
        "name": validate_text(name, "Employee name"),
        "department": validate_text(department, "Department"),
        "email": email,
        "leave_balance": validate_leave_balance(leave_balance),
        "active": True
    }

    employees.append(employee)
    save_data(EMPLOYEE_FILE, employees)

    return employee


def update_employee(employee_id, name=None, department=None,
                    email=None, leave_balance=None):

    employees = get_employees()
    employee_id = employee_id.upper()

    for employee in employees:

        if employee["employee_id"] != employee_id:
            continue

        if name is not None:
            employee["name"] = validate_text(name, "Employee name")

        if department is not None:
            employee["department"] = validate_text(
                department, "Department"
            )

        if email is not None:
            new_email = validate_email(email)

            if any(
                e["employee_id"] != employee_id
                and e["email"] == new_email
                for e in employees
            ):
                raise ValueError("Email already exists.")

            employee["email"] = new_email

        if leave_balance is not None:
            new_balance = validate_leave_balance(leave_balance)

            if new_balance < 0:
                raise ValueError("Invalid leave balance.")

            employee["leave_balance"] = new_balance

        save_data(EMPLOYEE_FILE, employees)
        return employee

    raise ValueError("Employee not found.")


def deactivate_employee(employee_id):
    employees = get_employees()

    for employee in employees:

        if employee["employee_id"] == employee_id.upper():
            employee["active"] = False
            save_data(EMPLOYEE_FILE, employees)
            return employee

    raise ValueError("Employee not found.")from uuid import uuid4

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_email,
    validate_leave_balance
)

EMPLOYEE_FILE = "employees.json"


def get_employees():
    return load_data(EMPLOYEE_FILE)


def find_employee(employee_id):
    employee_id = employee_id.upper()

    for employee in get_employees():
        if employee["employee_id"] == employee_id:
            return employee

    return None


def add_employee(name, department, email, leave_balance):
    employees = get_employees()

    email = validate_email(email)

    if any(e["email"] == email for e in employees):
        raise ValueError("Email already exists.")

    employee = {
        "employee_id": "EMP" + str(uuid4())[:6].upper(),
        "name": validate_text(name, "Employee name"),
        "department": validate_text(department, "Department"),
        "email": email,
        "leave_balance": validate_leave_balance(leave_balance),
        "active": True
    }

    employees.append(employee)
    save_data(EMPLOYEE_FILE, employees)

    return employee


def update_employee(employee_id, name=None, department=None,
                    email=None, leave_balance=None):

    employees = get_employees()
    employee_id = employee_id.upper()

    for employee in employees:

        if employee["employee_id"] != employee_id:
            continue

        if name is not None:
            employee["name"] = validate_text(name, "Employee name")

        if department is not None:
            employee["department"] = validate_text(
                department, "Department"
            )

        if email is not None:
            new_email = validate_email(email)

            if any(
                e["employee_id"] != employee_id
                and e["email"] == new_email
                for e in employees
            ):
                raise ValueError("Email already exists.")

            employee["email"] = new_email

        if leave_balance is not None:
            new_balance = validate_leave_balance(leave_balance)

            if new_balance < 0:
                raise ValueError("Invalid leave balance.")

            employee["leave_balance"] = new_balance

        save_data(EMPLOYEE_FILE, employees)
        return employee

    raise ValueError("Employee not found.")


def deactivate_employee(employee_id):
    employees = get_employees()

    for employee in employees:

        if employee["employee_id"] == employee_id.upper():
            employee["active"] = False
            save_data(EMPLOYEE_FILE, employees)
            return employee

    raise ValueError("Employee not found.")
