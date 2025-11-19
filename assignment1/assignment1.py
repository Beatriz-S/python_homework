# Write your code here.
# Task 1
def hello():
    return "Hello!"


# Task 2
def greet(name):
    return f"Hello, {name}!"

# Task 3
def calc(a, b, operation="multiply"):
    match operation:
        case "add":
            return a + b
        case "subtract":
            return a - b
        case "multiply":
            try:
                return a * b
            except TypeError:
                return "You can't multiply those values!"
        case "divide":
            if b == 0:
                return "You can't divide by 0!"
            return a / b
        case "modulo":
            return a % b
        case "int_divide":
            if b != 0:
                return a // b
        case "power":
            return a ** b
        case _:
            return "Invalid operation"

# Task 4
def data_type_conversion(value, target_type):
    try:
        match target_type:
            case "int":
                return int(value)
            case "float":
                return float(value)
            case "str":
                return str(value)
            case _:
                return f"You can't convert {value} into a {target_type}."
    except (ValueError, TypeError):
        return f"You can't convert {value} into a {target_type}."

# Task 5
def grade(*args):
    try:
        average = sum(args) / len(args)
        if average >= 90:
            return "A"
        elif average >= 80 and average < 90:
            return "B"
        elif average >= 70 and average < 80:
            return "C"
        elif average >= 60 and average < 70:
            return "D"
        else:
            return "F"
    except (TypeError, ZeroDivisionError):
        return "Invalid data was provided."
    except ValueError:
        return "Invalid data was provided."
    except Exception as e:
        return f"An error occurred: {e}"

# Task 6
def repeat(string, times):
    try:
        return string * times
    except (TypeError, ValueError):
        return "Invalid data was provided."


# Task 7
def student_scores(statistic, **kwargs):
    if statistic == "mean":
        scores = list(kwargs.values())
        return sum(scores) / len(scores)
    elif statistic == "best":
        # Find the student with the highest score
        best_student = max(kwargs, key=kwargs.get)
        return best_student

# Task 8
def titleize(string):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    words = string.split()
    
    for i, word in enumerate(words):
        # First word is always capitalized
        if i == 0:
            words[i] = word.capitalize()
        # Last word is always capitalized
        elif i == len(words) - 1:
            words[i] = word.capitalize()
        # Other words are capitalized unless they're little words
        elif word.lower() not in little_words:
            words[i] = word.capitalize()
        else:
            words[i] = word.lower()
    
    return " ".join(words)   

# Task 9
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result


# Task 10
def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result_words = []
    
    for word in words:
        # If word starts with a vowel, just add "ay"
        if word[0] in vowels:
            result_words.append(word + "ay")
        else:
            # Find where the consonant cluster ends
            consonant_cluster = ""
            i = 0
            while i < len(word) and word[i] not in vowels:
                # Special case for "qu"
                if i < len(word) - 1 and word[i] == 'q' and word[i + 1] == 'u':
                    consonant_cluster += "qu"
                    i += 2
                else:
                    consonant_cluster += word[i]
                    i += 1
            
            # Move consonant cluster to end and add "ay"
            rest_of_word = word[i:]
            result_words.append(rest_of_word + consonant_cluster + "ay")
    
    return " ".join(result_words)


print("-----------------------------------------")
print("Task 1")
print("-----------------------------------------")
print(hello())


print("-----------------------------------------")
print("Task 2")
print("-----------------------------------------")
print(greet("James"))

print("-----------------------------------------")
print("Task 3")
print("-----------------------------------------")
print(calc(5,6))

print("-----------------------------------------")
print("Task 4")
print("-----------------------------------------")
print(calc(5,6))
print(calc(5,6,"add"))
print(calc(20,5,"divide"))
print(calc(14,2.0,"multiply"))
print(calc(12.6, 4.4, "subtract"))
print(calc(9,5, "modulo"))
print(calc(10,0,"divide"))
print(calc("first", "second", "multiply"))

print("-----------------------------------------")
print("Task 4")
print("-----------------------------------------")
print(data_type_conversion("110", "int"))
print(data_type_conversion("5.5", "float"))
print(data_type_conversion(7,"float"))
print(data_type_conversion(91.1,"str"))
print(data_type_conversion("banana", "int"))

print("-----------------------------------------")
print("Task 5")
print("-----------------------------------------")
print(grade(75,85,95))
print(grade("three", "blind", "mice"))
print(grade(75,85,95,100))
print(grade(75,85,95,100,101))
print(grade(75,85,95,100,101, "string"))
print(grade(75,85,95,100,101, "string", 102))
print(grade(75,85,95,100,101, "string", 102, 103))
print(grade(75,85,95,100,101, "string", 102, 103, 104))
print(grade(75,85,95,100,101, "string", 102, 103, 104, 105))
print(grade(75,85,95,100,101, "string", 102, 103, 104, 105, 106))
print(grade(75,85,95,100,101, "string", 102, 103, 104, 105, 106, 107))

print("-----------------------------------------")
print("Task 6")
print("-----------------------------------------")
print(student_scores("mean", Tom=75, Dick=89, Angela=91))
print(student_scores("best", Tom=75, Dick=89, Angela=91, Frank=50 ))

print("-----------------------------------------")
print("Task 7")
print("-----------------------------------------")
print(repeat("up,", 4))
print(repeat("up,", "four"))
print(repeat("up,", 4.5))

print("-----------------------------------------")
print("Task 8")
print("-----------------------------------------")
print(titleize("war and peace"))
print(titleize("a separate peace"))
print(titleize("after on"))

print("-----------------------------------------")
print("Task 9")
print("-----------------------------------------")
print(hangman("difficulty","ic"))
print(hangman("difficulty","ic"))

# Task 10
print("-----------------------------------------")
print("Task 10")
print("-----------------------------------------")
print(pig_latin("apple"))
print(pig_latin("banana"))
print(pig_latin("cherry"))
print(pig_latin("quiet"))
print(pig_latin("square"))
print(pig_latin("the quick brown fox"))
