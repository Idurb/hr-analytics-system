import pandas as pd


ATTENDANCE_STATUS_COLUMNS = {
    "P": "present_days",
    "A": "absent_days",
    "L": "leave_days",
    "WFH": "wfh_days",
}


def build_attendance_summary(
    attendance: pd.DataFrame,
) -> pd.DataFrame:
    """
    Calculate employee-wise attendance totals.

    Args:
        attendance: Attendance records DataFrame.

    Returns:
        Employee-wise attendance summary.
    """
    required_columns = {"employee_id", "date", "status"}
    missing_columns = required_columns - set(attendance.columns)

    if missing_columns:
        raise ValueError(
            f"Attendance data is missing columns: "
            f"{sorted(missing_columns)}"
        )

    attendance = attendance.copy()

    attendance["status"] = (
        attendance["status"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    invalid_statuses = set(
        attendance.loc[
            ~attendance["status"].isin(
                ATTENDANCE_STATUS_COLUMNS
            ),
            "status",
        ]
    )

    if invalid_statuses:
        raise ValueError(
            f"Invalid attendance statuses found: "
            f"{sorted(invalid_statuses)}"
        )

    attendance["date"] = pd.to_datetime(
        attendance["date"],
        errors="raise",
    )

    attendance_summary = (
        attendance.groupby(
            ["employee_id", "status"]
        )
        .size()
        .unstack(fill_value=0)
        .rename(columns=ATTENDANCE_STATUS_COLUMNS)
        .reset_index()
    )

    for column_name in ATTENDANCE_STATUS_COLUMNS.values():
        if column_name not in attendance_summary.columns:
            attendance_summary[column_name] = 0

    attendance_summary["total_recorded_days"] = (
        attendance_summary["present_days"]
        + attendance_summary["absent_days"]
        + attendance_summary["leave_days"]
        + attendance_summary["wfh_days"]
    )

    selected_columns = [
        "employee_id",
        "present_days",
        "absent_days",
        "leave_days",
        "wfh_days",
        "total_recorded_days",
    ]

    return attendance_summary[selected_columns]