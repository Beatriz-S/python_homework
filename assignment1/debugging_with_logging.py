'''
Debugging with Logging
The logging module provides more control over output and is useful for larger projects or tracking complex issues. Unlike print, logging allows you to set levels to distinguish between informational messages, warnings, errors, and more.
Logging Levels

DEBUG: Detailed information, typically useful only for debugging.
INFO: Confirmation that things are working as expected.
WARNING: An indication that something unexpected happened, or indicative of future problems.
ERROR: A serious problem that prevented some part of the code from running.
To use logging:

Import the logging module.
Set up basic configuration with logging.basicConfig().
Use logging statements like logging.debug(), logging.info(), logging.warning(), and logging.error().
'''

# Step 1
import logging

# step 2
logging.basicConfig(level=logging.DEBUG)

# Step 3
def multiply(a, b):
    logging.debug(f"Multiplying {a} and {b}")
    result = a * b
    logging.info(f"Result is: {result}")
    return result

multiply(3, 5)

