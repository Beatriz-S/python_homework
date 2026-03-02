# Looping through a list
fruits = ["apple", "banana", "cherry"]

print("Looping through a list:")
print("fruits = ['apple', 'banana', 'cherry']")
for fruit in fruits:
    print(fruit)

# Using range to loop a specific number of times
# range(stop) where stop is greater than the last number generated
# range(start, stop) starts with a number other 0
# range(start, stop, step) uses the specified step size instead of 1 
print("Using range to loop a specific number of times:")
print("range(3) generates numbers 0, 1, 2")
for i in range(3):
    print("Loop iteration:", i)

# range(start, stop) starts with a number other 0
print("range(start, stop) starts with a number other 0:")
print("range(2, 6) generates numbers 2, 3, 4, 5")
for i in range(2, 6):
    print("Loop iteration:", i)


# range(start, stop, step) uses the specified step size instead of 1 
print("range(start, stop, step) uses the specified step size instead of 1:")
print("range(2, 10, 2) generates numbers 2, 4, 6, 8")
for i in range(2, 10, 2):
    print("Loop iteration:", i)
