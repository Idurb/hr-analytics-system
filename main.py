from services.attendance_service import (
    build_attendance_summary,
)
from services.data_loader import load_all_data
from services.employee_service import (
    build_employee_report,
    combine_employee_attendance_report,
)


def main() -> None:
    try:
        data = load_all_data()

        employee_report = build_employee_report(
            employees=data["employees"],
            departments=data["departments"],
            salary=data["salary"],
        )

        attendance_summary = build_attendance_summary(
            attendance=data["attendance"],
        )

        final_report = combine_employee_attendance_report(
            employee_report=employee_report,
            attendance_summary=attendance_summary,
        )

        print("\nFinal Employee Analytics Report:")
        print(final_report.to_string(index=False))

    except (
        FileNotFoundError,
        ValueError,
        KeyError,
    ) as exc:
        print(f"Application error: {exc}")


if __name__ == "__main__":
    main()