from services.data_loader import load_all_data


def main() -> None:
    try:
        data = load_all_data()

        employees = data["employees"]
        departments = data["departments"]
        attendance = data["attendance"]
        salary = data["salary"]

        print("\nEmployees:")
        print(employees.head())

        print("\nDepartments:")
        print(departments.head())

        print("\nAttendance:")
        print(attendance.head())

        print("\nSalary:")
        print(salary.head())

    except (FileNotFoundError, ValueError) as exc:
        print(f"Failed to load HR data: {exc}")


if __name__ == "__main__":
    main()