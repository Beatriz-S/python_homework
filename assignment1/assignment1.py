# Task 1: Hello
def hello():
    """Return a simple greeting string."""
    return "Hello!"


# Task 2: Greet with a Formatted String
def greet(name):
    """Return a greeting that includes the given name."""
    return f"Hello, {name}!"


# Task 3: Calculator
def calc(a , b, operation = "multiply"):
    """Return the result of a mathematical operation between two numbers."""
    try:
        match operation:
            case "add":
                return a + b
            case "subtract":
                return a - b
            case "multiply":
                return a * b
            case "divide":
                return a / b
            case "modulo":
                return a % b
            case _:
                return "Error: Invalid operation"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"


# Task 4: Data Type Conversion
def data_type_conversion(value, data_type):
    try:
        match data_type:
            case "float":
                return float(value)
            case "int":
                return int(value)
            case "str":
                return str(value)
            case _:
                return "Error: Invalid data type"
    except ValueError:
        return f"You can't convert {value} into a {data_type}."


# Task 5: Grading System, Using *args
def grade(*args):
    try:
        average = sum(args) / len(args)
        match average:
            case _ if average >= 90:
                return "A"
            case _ if average >= 80:
                return "B"
            case _ if average >= 70:
                return "C"
            case _ if average >= 60:
                return "D"
            case _:
                return "F"
    except (ValueError, TypeError):
        return "Invalid data was provided."


# Task 6: Use a For Loop with a Range
def repeat(string, count):
    """Return a string that is the old one repeated count times."""
    new_string = ""
    for i in range(count):
        new_string += string
    return new_string


# Task 7: Student Scores, Using **kwargs
def student_scores(type, **kwargs):
    # kwargs is a dictionary like: {"Alice": 90, "Bob": 75, "Carol": 88}
    if type == "best":
        best_name = None
        best_score = 0
        for name, score in kwargs.items():
            if score > best_score:
                best_score = score
                best_name = name
        return best_name
    elif type == "mean":
        total = 0
        for score in kwargs.values():
            total = total + score
        return total / len(kwargs)


# Task 8: Titleize, with String and List Operations
def titleize(string):
    """Return a string that is the old one capitalized as if it were a book title."""
    # little words are: "a", "on", "an", "the", "of", "and", "is", "in"
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    # split separates the sting by separating the words by spaces
    words = string.split()
    # store the capitalized words
    title_words = []
    # loop through the words
    for i, word in enumerate(words):
        # if the word is the first or last word, capitalize it
        if i ==0 or i == len(words)-1:
            title_words.append(word.capitalize())
        elif word in little_words:
            title_words.append(word)
        else:
            title_words.append(word.capitalize())   
    return " ".join(title_words)


# Task 9: Hangman, with more String Operations
def hangman(secret, guess):
    result = ""

    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_" 
    return result


# Task 10: Pig Latin, Another String Manipulation Exercise
def pig_latin(sentence):
    words = sentence.split()
    result = []
    vowels = "aeiou"

    for word in words:
        for i, letter in enumerate(word):
            if letter in vowels:
                break
        if word[:i].endswith("q"):
            i += 1
        if word[0] in vowels:
            result.append(word + "ay")
        else:
            result.append(word[i:] + word[:i] + "ay")
    return " ".join(result)
     





