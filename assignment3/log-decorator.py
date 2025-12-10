import logging
import functools

# Set up the logger (one-time setup)
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


# === TASK 1: Declare logger_decorator ===
def logger_decorator(func):
    """
    A decorator that logs the function name, arguments, and return value.
    """
    @functools.wraps(func)  # Preserves the original function's metadata
    def wrapper(*args, **kwargs):
        # Prepare the log message
        log_message = f"\nfunction: {func.__name__}\n"

        # Log positional arguments
        if args:
            log_message += f"positional parameters: {list(args)}\n"
        else:
            log_message += "positional parameters: none\n"

        # Log keyword arguments
        if kwargs:
            log_message += f"keyword parameters: {kwargs}\n"
        else:
            log_message += "keyword parameters: none\n"

        # Call the original function and capture its return value
        ret_value = func(*args, **kwargs)

        # Log the return value
        log_message += f"return: {ret_value}\n"

        # Write to log file
        logger.log(logging.INFO, log_message)

        # Return the result (so the decorated function still works normally)
        return ret_value

    return wrapper


# === TASK 2: Function with no parameters, returns nothing ===
@logger_decorator
def say_hello():
    """A simple function that takes no parameters and returns nothing."""
    print("Hello, World!")
    # Returns None implicitly


# === TASK 3: Function with variable positional args, returns True ===
@logger_decorator
def process_numbers(*args):
    """
    A function that takes any number of positional arguments.
    Returns True.
    """
    print(f"Processing numbers: {args}")
    return True


# === TASK 4: Function with variable keyword args, returns decorator ===
@logger_decorator
def configure_settings(**kwargs):
    """A function that takes keyword arguments and returns logger_decorator."""
    print(f"Configuring settings: {kwargs}")
    return logger_decorator


# === TASK 5: Call each decorated function in mainline code ===
if __name__ == "__main__":
    print("=== Testing Decorated Functions ===\n")

    # Call function 1: No parameters
    print("1. Calling say_hello():")
    say_hello()

    print("\n2. Calling process_numbers(1, 2, 3, 4, 5):")
    # Call function 2: With positional arguments
    result = process_numbers(1, 2, 3, 4, 5)
    print(f"   Returned: {result}")

    print("\n3. Calling configure_settings with keyword arguments:")
    # Call function 3: With keyword arguments
    result = configure_settings(theme='dark', language='en', debug=True)
    print(f"   Returned: {result}")

    print("\n=== Check decorator.log file for logged information ===")