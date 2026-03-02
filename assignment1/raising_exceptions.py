def check_age(age):
    if age < 18:
        raise ValueError("You must be at least 18 years old to access this content.")
    return True


try:
    check_age(16)
except ValueError as e:
    print(e)