import functools


# === TASK 1: Declare type_converter decorator that takes an argument ===
def type_converter(type_of_output):
    """
    A decorator that takes a type argument and converts the function's
    return value to that type.

    Args:
        type_of_output: The type to convert the return value to (e.g., str, int, float)
    """
    def decorator(func):
        """The actual decorator that wraps the function."""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Call the original function
            x = func(*args, **kwargs)
            # Convert the result to the specified type
            return type_of_output(x)
        return wrapper
    return decorator


# === TASK 2: Function returning int, decorated to convert to str ===
@type_converter(str)
def return_int():
    """Returns the integer 5, but will be converted to string."""
    return 5


# === TASK 3: Function returning string, decorated to convert to int ===
@type_converter(int)
def return_string():
    """Returns a string, but will attempt to convert to int (will fail!)."""
    return "not a number"


# === TASK 4: Mainline code to test the decorated functions ===
if __name__ == "__main__":
    print("=== Testing Type Converter Decorator ===\n")

    # Test 1: Converting int to string
    print("Test 1: Calling return_int() (decorated with @type_converter(str)):")
    y = return_int()
    print(f"  Returned value: {y}")
    print(f"  Type: {type(y).__name__}")  # This should print "str"
    print(f"  Expected: str\n")

    # Test 2: Trying to convert non-numeric string to int
    print("Test 2: Calling return_string() (decorated with @type_converter(int)):")
    try:
        y = return_string()
        print("  shouldn't get here!")
    except ValueError:
        print("  can't convert that string to an integer!")  # This is what should happen

