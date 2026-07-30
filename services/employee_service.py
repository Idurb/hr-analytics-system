import pandas as pd


def build_employee_report(
    employees: pd.DataFrame,
    departments: pd.DataFrame,
    salary: pd.DataFrame,
) -> pd.DataFrame:
    """
    Combine employee, department, and salary datasets.

    Args:
        employees: Employee details DataFrame.
        departments: Department details DataFrame.
        salary: Employee salary DataFrame.

    Returns:
        Combined employee report DataFrame.
    """
    employee_report = employees.merge(
        departments,
        on="department_id",
        how="left",
        validate="many_to_one",
    )

    employee_report = employee_report.merge(
        salary,
        on="employee_id",
        how="left",
        validate="one_to_one",
    )

    employee_report["basic_salary"] = (
        employee_report["basic_salary"].fillna(0)
    )

    employee_report["bonus"] = (
        employee_report["bonus"].fillna(0)
    )

    employee_report["total_salary"] = (
        employee_report["basic_salary"]
        + employee_report["bonus"]
    )

    selected_columns = [
        "employee_id",
        "name",
        "department_name",
        "manager_id",
        "joining_date",
        "basic_salary",
        "bonus",
        "total_salary",
    ]

    return employee_report[selected_columns]

def combine_employee_attendance_report(
    employee_report: pd.DataFrame,
    attendance_summary: pd.DataFrame,
) -> pd.DataFrame:
    """
    Add attendance totals to the employee report.

    Args:
        employee_report: Employee salary report.
        attendance_summary: Employee attendance summary.

    Returns:
        Combined employee analytics report.
    """
    combined_report = employee_report.merge(
        attendance_summary,
        on="employee_id",
        how="left",
        validate="one_to_one",
    )

    attendance_columns = [
        "present_days",
        "absent_days",
        "leave_days",
        "wfh_days",
        "total_recorded_days",
    ]

    combined_report[attendance_columns] = (
        combined_report[attendance_columns]
        .fillna(0)
        .astype(int)
    )

    return combined_report