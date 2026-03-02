'''
*What are args?
*args allows a function to accept any number of positional arguments, which are collected into a tuple. 
 A tuple is an immutable, ordered data structure. 
 
 Key Points:
Use *args when the exact number of arguments isn't known beforehand.
The collected arguments are treated as a tuple.
'''


def add_numbers(*args):
    return sum(args)

print("*args:")
print(add_numbers(1, 2, 3, 4))  # Output: 10


'''
**What are kwargs?
**kwargs allows a function to accept any number of keyword arguments, which are collected into a dictionary.  
A dictionary is an associative array similar to a Hash in Ruby or an object in JavaScript.  

Key Points:
Use **kwargs when you expect dynamic named parameters.
The collected arguments are treated as a dictionary.
'''


def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print("\n**kwargs:")
print_info(name="Tom", role="Developer", age=25)


'''
**Combining *args and kwargs
You can use both together to handle a mix of positional and keyword arguments.
'''


def mixed_function(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


print("\nCombining *args and kwargs:")
mixed_function(1, 2, 3, name="Tom", role="Developer")


# Another example of combining *args and kwargs with a default value
def mixed_function_2(*args, a_value="default"):
    print(f"args are {args} and a_value is {a_value}")


print("\nCombining *args and kwargs with a default value:")
mixed_function_2(1, 2, 3, a_value="override")