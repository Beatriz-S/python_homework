import csv
import traceback
import os
import custom_module
from datetime import datetime

# Task 2: Read a CSV File


def read_employees():
    """Read employees from CSV file and return dict with fields and rows."""
    result_dict = {}
    rows_list = []

    try:
        with open('../csv/employees.csv', 'r') as csv_file:
            csv_reader = csv.reader(csv_file)
            first_row = True

            for row in csv_reader:
                if first_row:
                    result_dict["fields"] = row
                    first_row = False
                else:
                    rows_list.append(row)

            result_dict["rows"] = rows_list

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, '
                f'Func.Name : {trace[2]}, Message : {trace[3]}'
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        exit(1)

    return result_dict


# Call the function and store in global variable
employees = read_employees()
print(employees)


# Task 3: Find the Column Index


def column_index(column_name):
    """Find the index of a column header in employees fields."""
    return employees["fields"].index(column_name)


# Call the function and store in global variable
employee_id_column = column_index("employee_id")
print(f"employee_id column index: {employee_id_column}")


# Task 4: Find the Employee First Name


def first_name(row_number):
    """Get the first name from a specific row number."""
    first_name_column = column_index("first_name")
    return employees["rows"][row_number][first_name_column]


# Task 5: Find the Employee: a Function in a Function


def employee_find(employee_id):
    """Find employee rows matching the given employee_id."""
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))
    return matches


# Task 6: Find the Employee with a Lambda


def employee_find_2(employee_id):
    """Find employee rows matching the given employee_id using lambda."""
    matches = list(filter(
        lambda row: int(row[employee_id_column]) == employee_id,
        employees["rows"]
    ))
    return matches


# Task 7: Sort the Rows by last_name Using a Lambda


def sort_by_last_name():
    """Sort the employee rows by last_name."""
    last_name_column = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_column])
    return employees["rows"]


# Sort by last name and print
sort_by_last_name()
print("\nEmployees sorted by last name:")
print(employees)


# Task 8: Create a dict for an Employee


def employee_dict(row):
    """Create a dict for an employee from a row, excluding employee_id."""
    return {
        field: value
        for field, value in zip(employees["fields"], row)
        if field != "employee_id"
    }


# Test the function with the first row
print("\nEmployee dict for first employee:")
print(employee_dict(employees["rows"][0]))


# Task 9: A dict of dicts, for All Employees


def all_employees_dict():
    """Create a dict of all employees with employee_id as keys."""
    return {
        row[employee_id_column]: employee_dict(row)
        for row in employees["rows"]
    }


# Test the function
print("\nAll employees as dict of dicts:")
print(all_employees_dict())


# Task 10: Use the os Module


def get_this_value():
    """Get the value of the THISVALUE environment variable."""
    return os.getenv("THISVALUE")


# Task 11: Creating Your Own Module


def set_that_secret(new_secret):
    """Set the secret in custom_module."""
    custom_module.set_secret(new_secret)


# Test the function
set_that_secret("my_new_secret")
print(f"\nCustom module secret: {custom_module.secret}")


# Task 12: Read minutes1.csv and minutes2.csv


def read_csv_file(filename):
    """Helper function to read CSV file and return dict."""
    result_dict = {}
    rows_list = []

    try:
        with open(filename, 'r') as csv_file:
            csv_reader = csv.reader(csv_file)
            first_row = True

            for row in csv_reader:
                if first_row:
                    result_dict["fields"] = row
                    first_row = False
                else:
                    # Convert row to tuple
                    rows_list.append(tuple(row))

            result_dict["rows"] = rows_list

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, '
                f'Func.Name : {trace[2]}, Message : {trace[3]}'
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        exit(1)

    return result_dict


def read_minutes():
    """Read minutes from both CSV files and return two dicts."""
    minutes1 = read_csv_file('../csv/minutes1.csv')
    minutes2 = read_csv_file('../csv/minutes2.csv')
    return minutes1, minutes2


# Call the function and store in global variables
minutes1, minutes2 = read_minutes()
print("\nMinutes1:")
print(minutes1)
print("\nMinutes2:")
print(minutes2)


# Task 13: Create minutes_set


def create_minutes_set():
    """Create a set combining all unique rows from minutes1 and minutes2."""
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)


# Call the function and store in global variable
minutes_set = create_minutes_set()
print(f"\nMinutes set: {len(minutes_set)} unique entries")
print(minutes_set)


# Task 14: Convert to datetime


def create_minutes_list():
    """Convert minutes_set to list with datetime objects."""
    minutes_as_list = list(minutes_set)
    return list(map(
        lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
        minutes_as_list
    ))


# Call the function and store in global variable
minutes_list = create_minutes_list()
print("\nMinutes list with datetime objects:")
print(minutes_list)


# Task 15: Write Out Sorted List


def write_sorted_list():
    """Sort minutes_list by date and write to CSV file."""
    # Sort by datetime (second element of tuple)
    minutes_list.sort(key=lambda x: x[1])

    # Convert datetime objects back to strings
    sorted_list = list(map(
        lambda x: (x[0], x[1].strftime("%B %d, %Y")),
        minutes_list
    ))

    # Write to CSV file
    try:
        with open('./minutes.csv', 'w', newline='') as csv_file:
            csv_writer = csv.writer(csv_file)
            # Write header row
            csv_writer.writerow(minutes1["fields"])
            # Write data rows
            csv_writer.writerows(sorted_list)
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, '
                f'Func.Name : {trace[2]}, Message : {trace[3]}'
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
        exit(1)

    return sorted_list


# Call the function
sorted_minutes = write_sorted_list()
print("\nSorted minutes written to ./minutes.csv")
print(f"First entry: {sorted_minutes[0]}")
print(f"Last entry: {sorted_minutes[-1]}")
