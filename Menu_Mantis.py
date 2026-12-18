
import os


# STEP 1: PROGRAM STRUCTURE AND OVERVIEW

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def show_lesson(title, info, code, output):
    clear()
    print("||| " + title + " |||")
    print("------------------------------")
    print(info)
    print("\nExample:")
    print(code)
    print("\nOutput:")
    print(output)
    input("\nPress Enter to continue...")


def wrong_choice():
    print("Wrong choice! Please try again.")
    input("Press Enter to continue...")


# STEP 2: IMPLEMENTATION OF MAIN MENU


def main_menu():
    while True:
        clear()
        print("=== MAIN MENU ===")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print_menu()
        elif choice == "2":
            variables_menu()
        elif choice == "3":
            operators_menu()
        elif choice == "4":
            conditionals_menu()
        elif choice == "5":
            loops_menu()
        elif choice == "6":
            lists_menu()
        elif choice == "7":
            functions_menu()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            wrong_choice()


# STEP 3 AND 4: SUBMENUS AND PROGRAMS FOR EACH TOPIC


# PRINT STATEMENTS

def print_menu():
    while True:
        clear()
        print("=== PRINT STATEMENTS ===")
        print("1. Simple Print")
        print("2. Printing Multiple Values")
        print("3. New Line")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "Simple Print",
                "The print() function displays text on the screen.",
                'print("Hello World!")',
                "Hello World!"
            )
        elif choice == "2":
            show_lesson(
                "Printing Multiple Values",
                "The print() function can display multiple values.",
                'print("Hello", "Johnpaul")',
                "Hello Johnpaul"
            )
        elif choice == "3":
            show_lesson(
                "New Line",
                "The \\n symbol moves text to a new line.",
                'print("Hello\\nWorld")',
                "Hello\nWorld"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()


# VARIABLES

def variables_menu():
    while True:
        clear()
        print("=== VARIABLES ===")
        print("1. String Variable")
        print("2. Integer Variable")
        print("3. Multiple Variables")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "String Variable",
                "A string is text. Put it inside quotes.",
                'name = "Johnpaul"\nprint(name)',
                "Johnpaul"
            )
        elif choice == "2":
            show_lesson(
                "Integer Variable",
                "An integer is a whole number. No quotes needed.",
                "age = 23\nprint(age)",
                "23"
            )
        elif choice == "3":
            show_lesson(
                "Multiple Variables",
                "You can make many variables and print them together.",
                'name = "Johnpaul"\nage = 23\nprint(name, age)',
                "Johnpaul 23"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()


# OPERATORS

def operators_menu():
    while True:
        clear()
        print("=== OPERATORS ===")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "Arithmetic Operators",
                "Used for math: + - * /",
                "a = 10\nb = 5\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)",
                "15\n5\n50\n2.0"
            )
        elif choice == "2":
            show_lesson(
                "Comparison Operators",
                "They compare two values. The answer is True or False.\n== equal, != not equal, > greater, < less",
                "a = 10\nb = 5\nprint(a == b)\nprint(a != b)\nprint(a > b)\nprint(a < b)",
                "False\nTrue\nTrue\nFalse"
            )
        elif choice == "3":
            show_lesson(
                "Logical Operators",
                "and = both must be True\nor = at least one is True\nnot = gives the opposite",
                "sunny = True\nrainy = False\nprint(sunny and rainy)\nprint(sunny or rainy)\nprint(not sunny)",
                "False\nTrue\nFalse"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()


# CONDITIONALS

def conditionals_menu():
    while True:
        clear()
        print("=== CONDITIONALS ===")
        print("1. If Statement")
        print("2. If-Else Statement")
        print("3. Elif Statement")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "If Statement",
                "The code runs only if the condition is True.",
                'age = 20\nif age >= 18:\n    print("You are an adult")',
                "You are an adult"
            )
        elif choice == "2":
            show_lesson(
                "If-Else Statement",
                "If the condition is False, the else part runs.",
                'age = 15\nif age >= 18:\n    print("Adult")\nelse:\n    print("Minor")',
                "Minor"
            )
        elif choice == "3":
            show_lesson(
                "Elif Statement",
                "Use elif to check another condition.",
                'score = 85\nif score >= 90:\n    print("Excellent")\nelif score >= 75:\n    print("Passed")\nelse:\n    print("Failed")',
                "Passed"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()


# LOOPS

def loops_menu():
    while True:
        clear()
        print("=== LOOPS ===")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Break Statement")
        print("4. Continue Statement")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "For Loop",
                "It repeats code a set number of times.",
                "for i in range(1, 6):\n    print(i)",
                "1\n2\n3\n4\n5"
            )
        elif choice == "2":
            show_lesson(
                "While Loop",
                "It repeats code while the condition is True.",
                'count = 1\nwhile count <= 3:\n    print("Hello")\n    count = count + 1',
                "Hello\nHello\nHello"
            )
        elif choice == "3":
            show_lesson(
                "Break Statement",
                "break stops the loop.",
                "for i in range(1, 6):\n    if i == 3:\n        break\n    print(i)",
                "1\n2"
            )
        elif choice == "4":
            show_lesson(
                "Continue Statement",
                "continue skips the current turn.",
                "for i in range(1, 6):\n    if i == 3:\n        continue\n    print(i)",
                "1\n2\n4\n5"
            )
        elif choice == "5":
            break
        else:
            wrong_choice()


# LISTS

def lists_menu():
    while True:
        clear()
        print("=== LISTS ===")
        print("1. Creating Lists")
        print("2. Accessing Items")
        print("3. Modifying Lists")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "Creating Lists",
                "A list stores many values. Use square brackets.",
                'fruits = ["apple", "banana", "mango"]\nprint(fruits)',
                "['apple', 'banana', 'mango']"
            )
        elif choice == "2":
            show_lesson(
                "Accessing Items",
                "Use the position number. Counting starts at 0.",
                'fruits = ["apple", "banana", "mango"]\nprint(fruits[0])\nprint(fruits[2])',
                "apple\nmango"
            )
        elif choice == "3":
            show_lesson(
                "Modifying Lists",
                "You can change, add, or remove an item.",
                'fruits = ["apple", "banana", "mango"]\nfruits[1] = "grapes"\nfruits.append("orange")\nfruits.remove("apple")\nprint(fruits)',
                "['grapes', 'mango', 'orange']"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()


# FUNCTIONS

def functions_menu():
    while True:
        clear()
        print("=== FUNCTIONS ===")
        print("1. Defining Functions")
        print("2. Calling Functions")
        print("3. Function Parameters")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_lesson(
                "Defining Functions",
                "A function is a block of code with a name. Use def to make one.",
                'def greet():\n    print("Hello!")',
                "(Nothing yet, the function is not called)"
            )
        elif choice == "2":
            show_lesson(
                "Calling Functions",
                "Type the function name with () to run it.",
                'def greet():\n    print("Hello!")\n\ngreet()',
                "Hello!"
            )
        elif choice == "3":
            show_lesson(
                "Function Parameters",
                "A parameter lets you send a value into a function.",
                'def greet(name):\n    print("Hello,", name)\n\ngreet("Johnpaul")',
                "Hello, Johnpaul"
            )
        elif choice == "4":
            break
        else:
            wrong_choice()




main_menu()

