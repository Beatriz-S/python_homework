import csv


# === TASK 1: Read CSV file into a list of lists ===
def read_employees_csv():
    """Read the employees CSV file and return a list of lists."""
    with open('../csv/employees.csv', 'r') as file:
        csv_reader = csv.reader(file)
        # Convert the csv reader object to a list of lists
        employees_data = list(csv_reader)
    return employees_data


# === TASK 2: Create list of full names using list comprehension ===
def create_full_names(employees_data):
    """
    Create a list of full names (first_name + space + last_name).
    Skip the header row (index 0).
    """
    # List comprehension that skips the header and combines first + last name
    full_names = [
        row[1] + " " + row[2]  # row[1] is first_name, row[2] is last_name
        for row in employees_data[1:]  # Skip header by slicing from index 1
    ]
    return full_names


# === TASK 3: Filter names containing the letter "e" ===
def filter_names_with_e(names_list):
    """
    Create a list of names that contain the letter 'e' (case-insensitive).
    """
    # List comprehension with a condition to filter names
    names_with_e = [
        name
        for name in names_list
        if 'e' in name.lower()  # Check if 'e' exists (case-insensitive)
    ]
    return names_with_e


# === MAINLINE: Execute the tasks ===
if __name__ == "__main__":
    print("=== List Comprehensions Practice ===\n")

    # Task 1: Read the CSV file
    print("Step 1: Reading employees.csv...")
    employees = read_employees_csv()
    print(f"  Loaded {len(employees)} rows (including header)\n")

    # Task 2: Create full names list
    print("Step 2: Creating full names list (first_name + last_name):")
    full_names = create_full_names(employees)
    print(f"  Total employees: {len(full_names)}")
    print(f"  Full names list:")
    for name in full_names:
        print(f"    - {name}")
    print()

    # Task 3: Filter names with letter "e"
    print("Step 3: Filtering names that contain the letter 'e':")
    names_with_e = filter_names_with_e(full_names)
    print(f"  Names with 'e': {len(names_with_e)} out of {len(full_names)}")
    print(f"  Filtered list:")
    for name in names_with_e:
        print(f"    - {name}")

