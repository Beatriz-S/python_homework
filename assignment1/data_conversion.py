'''
Data Conversion:
Data conversion, or type casting, is the process of converting one data type to another. 
Python provides several built-in functions to make this easy. Common conversion functions include int(), float(), str(), and bool(). 
Notice that these conversion functions line up with the data types demonstrated in the previous section.
'''


# Convert a string to an integer
def string_to_integer(string):
    return int(string)


# Convert an integer to a float
def integer_to_float(integer):
    return float(integer)


#convert a number to a string
def number_to_string(number):
    return str(number)


#convert to a boolean
def boolean_conversion(value):
    return bool(value)

# Convert a string to an integer
num_str = "42"
num_int = string_to_integer(num_str)  # 42 (integer)
print(f'The integer value of "{num_str}" is {num_int}')

# Convert an integer to a float
num_float = integer_to_float(num_int) # 42.0 (float)
print("The float value of", num_int, "is", num_float)

# Convert a number to a string
num_str_again = str(num_int)  # "42" (string)
print(f'The string value of {num_int} is "{num_str_again}"')

# Convert to a Boolean
is_empty = not bool("")  # True 
is_non_zero = bool(5)  # True (non-zero numbers are considered True)
print(f'The boolean value of an empty string is {is_empty}')
print(f'The boolean value of a non-zero number is {is_non_zero}')

'''
Implicit vs. Explicit Conversion:
Python sometimes performs implicit conversion (automatic type conversion), such as when adding an integer and a float, 
the result is automatically a float.
However, for more control, it’s usually better to use explicit conversion with the functions above.
'''
# Implicit conversion
result = 3 + 2.5  # 5.5 (float, because Python converts the integer to float)
print(f'The result of 3 + 2.5 is {result}')
# Explicit conversion
result = int(2.8) + 3  # 5 (integer, because we explicitly converted the float to int)
print(f'The result of int(2.8) + 3 is {result}')
