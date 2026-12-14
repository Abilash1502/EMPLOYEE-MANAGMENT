
# employee_management.py - Single-File Employee Management System

# Global variables
FILE_NAME = "employees.txt"
OUTPUT_FILE = "output.txt"
COMPANY_NAME = "TechCorp Solutions"


# --- Custom Exceptions ---
class EmployeeNotFoundError(Exception):
    pass


class DuplicateEmployeeError(Exception):
    pass


# --- Output File Handling ---
def write_output(message):
    """Write program output into output.txt"""
    with open(OUTPUT_FILE, "a") as file:
        file.write(str(message) + "\n")


def display_and_save(message):
    """Display output and save it into output.txt"""
    print(message)
    write_output(message)


# --- Classes & Objects ---
class Person:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def display_role(self):
        return "General Person"


class Employee(Person):
    def __init__(
        self, emp_id, name, department,
        basic_salary, allowance, deductions, role="Employee"
    ):
        super().__init__(emp_id, name)
        self.department = department
        self.basic_salary = float(basic_salary)
        self.allowance = float(allowance)
        self.deductions = float(deductions)
        self.role = role

    def calculate_net_salary(self):
        assert self.basic_salary >= 0, "Basic salary cannot be negative."
        assert self.allowance >= 0, "Allowance cannot be negative."
        assert self.deductions >= 0, "Deductions cannot be negative."

        return self.basic_salary + self.allowance - self.deductions

    def display_role(self):
        return f"Employee ({self.department})"

    def to_file_string(self):
        return (
            f"{self.emp_id}|{self.name}|{self.department}|"
            f"{self.basic_salary}|{self.allowance}|"
            f"{self.deductions}|{self.role}\n"
        )


class Manager(Employee):
    def __init__(
        self, emp_id, name, department,
        basic_salary, allowance, deductions
    ):
        super().__init__(
            emp_id, name, department,
            basic_salary, allowance, deductions,
            role="Manager"
        )

    def display_role(self):
        return f"Manager ({self.department} Dept)"


# --- File Handling Functions ---
def load_employees(file_path=FILE_NAME):
    employees = []

    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split("|")

                emp_id, name, dept, basic, allow, ded, role = parts

                if role == "Manager":
                    employees.append(
                        Manager(emp_id, name, dept, basic, allow, ded)
                    )
                else:
                    employees.append(
                        Employee(emp_id, name, dept, basic, allow, ded)
                    )

    except FileNotFoundError:
        with open(file_path, "w") as file:
            pass

    return employees


def append_employee(employee, file_path=FILE_NAME):
    with open(file_path, "a") as file:
        file.write(employee.to_file_string())


def save_all_employees(employees, file_path=FILE_NAME):
    with open(file_path, "w") as file:
        for emp in employees:
            file.write(emp.to_file_string())


# --- Core Operation Functions ---

# 1. Add Employee
def add_employee():
    employees = load_employees()
    existing_ids = list(map(lambda e: e.emp_id, employees))

    try:
        emp_id = input("Enter Employee ID: ").strip()

        assert emp_id != "", "Employee ID cannot be empty."

        if emp_id in existing_ids:
            raise DuplicateEmployeeError(
                f"Employee ID '{emp_id}' already exists."
            )

        name = input("Enter Name: ").strip()
        department = input("Enter Department: ").strip()

        role_choice = input(
            "Role (1 for Employee, 2 for Manager): "
        ).strip()

        basic = float(input("Enter Basic Salary: "))
        allowance = float(input("Enter Allowance: "))
        deductions = float(input("Enter Deductions: "))

        assert (
            basic >= 0 and allowance >= 0 and deductions >= 0
        ), "Salary values must be non-negative."

        if role_choice == "2":
            new_emp = Manager(
                emp_id, name, department,
                basic, allowance, deductions
            )
        else:
            new_emp = Employee(
                emp_id, name, department,
                basic, allowance, deductions
            )

        append_employee(new_emp)

        message = (
            f"Employee '{name}' added successfully "
            f"to {COMPANY_NAME}!"
        )

        display_and_save(message)

    except (ValueError, AssertionError, DuplicateEmployeeError) as err:
        display_and_save(f"Error: {err}")


# 2. View All Employees
def view_all_employees():
    employees = load_employees()

    if not employees:
        display_and_save("No employee records found.")
        return

    output = f"\n--- {COMPANY_NAME} - Employee Records ---\n"

    for i, emp in enumerate(employees, start=1):
        net = emp.calculate_net_salary()

        output += (
            f"{i}. ID: {emp.emp_id} | Name: {emp.name} | "
            f"Role: {emp.display_role()} | "
            f"Net Salary: {net:.2f}\n"
        )

    display_and_save(output)


# 3. Search Employee
def search_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to search: ").strip()

    try:
        found = None

        for emp in employees:
            if emp.emp_id == emp_id:
                found = emp
                break

        if found is None:
            raise EmployeeNotFoundError(
                f"No employee found with ID '{emp_id}'."
            )

        output = (
            f"\nFound: ID={found.emp_id}, Name={found.name}, "
            f"Role={found.display_role()}\n"
            f"Basic: {found.basic_salary:.2f}, "
            f"Allowance: {found.allowance:.2f}, "
            f"Deductions: {found.deductions:.2f}"
        )

        display_and_save(output)

    except EmployeeNotFoundError as err:
        display_and_save(f"Error: {err}")


# 4. Update Employee
def update_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to update: ").strip()

    try:
        target = None

        for emp in employees:
            if emp.emp_id == emp_id:
                target = emp
                break

        if target is None:
            raise EmployeeNotFoundError(
                f"No employee found with ID '{emp_id}'."
            )

        print("Leave blank to keep current value.")

        new_name = input(
            f"New Name ({target.name}): "
        ).strip()

        new_dept = input(
            f"New Department ({target.department}): "
        ).strip()

        new_basic = input(
            f"New Basic Salary ({target.basic_salary}): "
        ).strip()

        new_allow = input(
            f"New Allowance ({target.allowance}): "
        ).strip()

        new_ded = input(
            f"New Deductions ({target.deductions}): "
        ).strip()

        if new_name:
            target.name = new_name

        if new_dept:
            target.department = new_dept

        if new_basic:
            target.basic_salary = float(new_basic)

        if new_allow:
            target.allowance = float(new_allow)

        if new_ded:
            target.deductions = float(new_ded)

        assert (
            target.basic_salary >= 0
            and target.allowance >= 0
            and target.deductions >= 0
        ), "Values cannot be negative."

        save_all_employees(employees)

        display_and_save("Employee record updated successfully!")

    except (EmployeeNotFoundError, ValueError, AssertionError) as err:
        display_and_save(f"Error: {err}")


# 5. Delete Employee
def delete_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to delete: ").strip()

    try:
        updated_list = [
            emp for emp in employees if emp.emp_id != emp_id
        ]

        if len(updated_list) == len(employees):
            raise EmployeeNotFoundError(
                f"No employee found with ID '{emp_id}'."
            )

        save_all_employees(updated_list)

        display_and_save(
            f"Employee '{emp_id}' deleted successfully!"
        )

    except EmployeeNotFoundError as err:
        display_and_save(f"Error: {err}")


# 6. Calculate Net Salary
def calculate_salary():
    employees = load_employees()
    emp_id = input(
        "Enter Employee ID to calculate net salary: "
    ).strip()

    try:
        found = None

        for emp in employees:
            if emp.emp_id == emp_id:
                found = emp
                break

        if found is None:
            raise EmployeeNotFoundError(
                f"No employee found with ID '{emp_id}'."
            )

        net_salary = found.calculate_net_salary()

        output = (
            f"\n--- Salary Slip for {found.name} "
            f"({found.emp_id}) ---\n"
            f"Basic Salary : {found.basic_salary:.2f}\n"
            f"Allowance    : {found.allowance:.2f}\n"
            f"Deductions   : {found.deductions:.2f}\n"
            f"Net Salary   : {net_salary:.2f}"
        )

        display_and_save(output)

    except (EmployeeNotFoundError, AssertionError) as err:
        display_and_save(f"Error: {err}")


# --- Main Console Menu ---
def main():
    # Create output file if it does not exist
    with open(OUTPUT_FILE, "a") as file:
        pass

    display_and_save(
        f"\n===== {COMPANY_NAME} Employee Management System ====="
    )

    while True:
        print("\n=== Employee Management System ===")
        print("1. Add New Employee")
        print("2. View All Employees")
        print("3. Search Employee by ID")
        print("4. Update Employee Details")
        print("5. Delete Employee Record")
        print("6. Calculate Employee Net Salary")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_all_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            update_employee()

        elif choice == "5":
            delete_employee()

        elif choice == "6":
            calculate_salary()

        elif choice == "7":
            display_and_save(
                "Exiting Employee Management System. Goodbye!"
            )
            break

        else:
            display_and_save(
                "Invalid choice. Please enter a number from 1 to 7."
            )


# --- Program Execution ---
if __name__ == "__main__":
    main()
