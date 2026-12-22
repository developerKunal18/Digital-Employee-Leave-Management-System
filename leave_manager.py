from uuid import uuid4

from storage import load_data, save_data
from employee_manager import (
    get_employees,
    find_employee
)

from validators import (
    validate_date,
    calculate_leave_days,
    validate_text
)

LEAVE_FILE = "leaves.json"


def get_leaves():
    return load_data(LEAVE_FILE)


def find_leave(leave_id):
    for leave in get_leaves():

        if leave["leave_id"] == leave_id.upper():
            return leave

    return None


def request_leave(employee_id, leave_type,
                  start_date, end_date, reason):

    employee = find_employee(employee_id)

    if not employee:
        raise ValueError("Employee not found.")

    if not employee["active"]:
        raise ValueError("Inactive employees cannot request leave.")

    start = validate_date(start_date)
    end = validate_date(end_date)

    if start < __import__("datetime").date.today():
        raise ValueError("Leave cannot start in the past.")

    days = calculate_leave_days(start, end)

    leave_type = validate_text(leave_type, "Leave type")
    reason = validate_text(reason, "Reason")

    if days > employee["leave_balance"]:
        raise ValueError("Insufficient leave balance.")

    leaves = get_leaves()

    for leave in leaves:

        if (
            leave["employee_id"] == employee_id.upper()
            and leave["status"] in ["Pending", "Approved"]
        ):
            old_start = validate_date(leave["start_date"])
            old_end = validate_date(leave["end_date"])

            if start <= old_end and end >= old_start:
                raise ValueError(
                    "This leave overlaps another pending or approved request."
                )

    leave = {
        "leave_id": "LEV" + str(uuid4())[:6].upper(),
        "employee_id": employee_id.upper(),
        "leave_type": leave_type,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "days": days,
        "reason": reason,
        "status": "Pending",
        "admin_comment": ""
    }

    leaves.append(leave)
    save_data(LEAVE_FILE, leaves)

    return leave


def approve_leave(leave_id, comment=""):
    leaves = get_leaves()
    employees = get_employees()

    for leave in leaves:

        if leave["leave_id"] != leave_id.upper():
            continue

        if leave["status"] != "Pending":
            raise ValueError("Only pending requests can be approved.")

        employee = next(
            (
                e for e in employees
                if e["employee_id"] == leave["employee_id"]
            ),
            None
        )

        if not employee:
            raise ValueError("Employee not found.")

        if not employee["active"]:
            raise ValueError("Inactive employee leave cannot be approved.")

        if employee["leave_balance"] < leave["days"]:
            raise ValueError("Insufficient leave balance.")

        employee["leave_balance"] -= leave["days"]

        leave["status"] = "Approved"
        leave["admin_comment"] = comment.strip()

        save_data("employees.json", employees)
        save_data(LEAVE_FILE, leaves)

        return leave

    raise ValueError("Leave request not found.")


def reject_leave(leave_id, comment=""):
    leaves = get_leaves()

    for leave in leaves:

        if leave["leave_id"] == leave_id.upper():

            if leave["status"] != "Pending":
                raise ValueError("Only pending requests can be rejected.")

            leave["status"] = "Rejected"
            leave["admin_comment"] = comment.strip()

            save_data(LEAVE_FILE, leaves)
            return leave

    raise ValueError("Leave request not found.")


def cancel_leave(leave_id):
    leaves = get_leaves()
    employees = get_employees()

    for leave in leaves:

        if leave["leave_id"] != leave_id.upper():
            continue

        if leave["status"] == "Cancelled":
            raise ValueError("Leave is already cancelled.")

        if leave["status"] == "Rejected":
            raise ValueError("Rejected leave cannot be cancelled.")

        if leave["status"] == "Approved":
            employee = next(
                (
                    e for e in employees
                    if e["employee_id"] == leave["employee_id"]
                ),
                None
            )

            if employee:
                employee["leave_balance"] += leave["days"]
                save_data("employees.json", employees)

        leave["status"] = "Cancelled"

        save_data(LEAVE_FILE, leaves)
        return leave

    raise ValueError("Leave request not found.")


def get_employee_leave_history(employee_id):
    return [
        leave for leave in get_leaves()
        if leave["employee_id"] == employee_id.upper()
    ]


def get_pending_leaves():
    return [
        leave for leave in get_leaves()
        if leave["status"] == "Pending"
    ]


def get_leave_summary():
    leaves = get_leaves()

    return {
        "total_requests": len(leaves),
        "pending": sum(1 for l in leaves if l["status"] == "Pending"),
        "approved": sum(1 for l in leaves if l["status"] == "Approved"),
        "rejected": sum(1 for l in leaves if l["status"] == "Rejected"),
        "cancelled": sum(1 for l in leaves if l["status"] == "Cancelled")
    }
