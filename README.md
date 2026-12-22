# Digital Employee Leave Management System

A Python-based employee leave management application that
allows organizations to maintain employee information,
process leave applications, and track leave balances.

## Features

- Add and manage employees.
- Update employee information.
- Deactivate employees.
- Submit leave applications.
- Approve or reject leave requests.
- Cancel leave requests.
- Automatically deduct approved leave days.
- Restore balance when approved leave is cancelled.
- Prevent overlapping leave applications.
- Check employee leave balance.
- View leave history.
- Generate leave summaries.
- Export employee and leave reports to CSV.

## Technologies Used

- Python 3
- JSON
- CSV
- UUID
- DateTime
- File Handling

## Installation

Clone or download the repository.

Open the project folder in the terminal.

Create a virtual environment:

    python -m venv venv

Activate it on Windows:

    venv\Scripts\activate

Activate it on Linux/macOS:

    source venv/bin/activate

Install requirements:

    pip install -r requirements.txt

## Run Application

    python main.py

## Application Workflow

1. Add an employee.
2. Save the generated employee ID.
3. Submit a leave request using that employee ID.
4. View pending leave requests.
5. Approve or reject the request.
6. Check the employee's updated leave balance.
7. View the employee's leave history.
8. Export employee and leave reports.

## Leave Status

- Pending
- Approved
- Rejected
- Cancelled

## Reports

Reports are generated inside the reports directory:

- employee_report.csv
- leave_report.csv

## Data Storage

Employee and leave information is stored in local JSON files.

The data directory is excluded from Git to avoid uploading
personal employee records.

## Important Notes

- Leave is calculated using calendar days, including weekends.
- This project uses a single annual leave balance per employee.
- It does not implement half-day or hourly leave.
- It is a local command-line learning application.
- It does not include login or role-based permissions.
- Leave approval is performed manually by the administrator.
- Approved leave cancellation restores the deducted balance.

## Future Improvements

- Add a Tkinter graphical interface.
- Build a Django web application.
- Add employee and administrator login.
- Support different leave categories.
- Add monthly and yearly leave reports.
- Add email notifications.
- Add holiday calendar integration.

## License

For educational purposes.
