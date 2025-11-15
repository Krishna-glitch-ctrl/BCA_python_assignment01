# Name: Krishna
# Roll No: 2501660036
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date: 12 November 2025

def welcome():
    print("-" * 60)
    print("\t\tSTUDENT PROFILE CONSOLE APP")
    print("-" * 60)
    print("This tool collects your basic details, demonstrates Python operators,")
    print("applies string methods and prints a formatted student profile card.")
    print()

def get_student_info():
    # Task 2: Inputs & variable handling (with type conversions)
    name = input("Enter full name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    program = input("Enter program (e.g., BCA): ").strip()
    university = input("Enter university name: ").strip()
    city = input("Enter city: ").strip()
    # Age should be integer; keep prompting until valid
    while True:
        age_input = input("Enter age: ").strip()
        try:
            age = int(age_input)
            break
        except ValueError:
            print("Please enter a valid integer for age.")
    hobby = input("Enter hobby: ").strip()
    print()
    return {
        "name": name,
        "roll_no": roll_no,
        "program": program,
        "university": university,
        "city": city,
        "age": age,
        "hobby": hobby
    }

def operators_demo():
    print("=== Operators Demonstration ===")
    # Ask for two numbers (floats allowed)
    while True:
        a_str = input("Enter first number: ").strip()
        b_str = input("Enter second number: ").strip()
        try:
            a = float(a_str)
            b = float(b_str)
            break
        except ValueError:
            print("Please enter valid numbers (e.g., 12 or 3.5). Try again.")
    print()
    # Arithmetic operators
    print("Arithmetic operators:")
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    if b != 0:
        print(f"{a} / {b} = {a / b}")
        print(f"{a} % {b} = {a % b}")
        print(f"{a} // {b} = {a // b}")
    else:
        print("Division, modulus, floor-division: skipped because second number is 0.")
    print(f"{a} ** {b} = {a ** b}")
    print()

    # Assignment operators
    print("Assignment operators (example using variable 'c'):")
    c = a
    print(f"c = {c}")
    c += b
    print(f"c += b -> {c}")
    c -= b
    print(f"c -= b -> {c}")
    c *= 1  # no change but demonstrating
    print(f"c *= 1 -> {c}")
    print()

    # Comparison operators
    print("Comparison operators:")
    print(f"{a} == {b} -> {a == b}")
    print(f"{a} != {b} -> {a != b}")
    print(f"{a} > {b} -> {a > b}")
    print(f"{a} < {b} -> {a < b}")
    print(f"{a} >= {b} -> {a >= b}")
    print(f"{a} <= {b} -> {a <= b}")
    print()

    # Logical operators
    print("Logical operators:")
    print(f"(a > 0) and (b > 0) -> {(a > 0) and (b > 0)}")
    print(f"(a > 0) or (b > 0)  -> {(a > 0) or (b > 0)}")
    print(f"not (a == b)        -> {not (a == b)}")
    print()

    # Identity operators
    print("Identity operators (is / is not):")
    x = int(a) if a.is_integer() else a
    y = int(b) if b.is_integer() else b
    print(f"x = {x} (type {type(x)}), y = {y} (type {type(y)})")
    print(f"x is y -> {x is y}")
    print(f"x is not y -> {x is not y}")
    print()

    # Membership operators (example with strings)
    s1 = input("Enter a small word to test membership in your name (e.g. 'an'): ").strip()
    sample_name = input("Enter a sample name for membership checks (or press Enter to reuse your full name): ").strip()
    if sample_name == "":
        sample_name = " ".join([w for w in []])  # won't be used - just placeholder
    print(f"Is '{s1}' in '{sample_name}'? -> {s1 in sample_name}")
    print(f"Is '{s1}' not in '{sample_name}'? -> {s1 not in sample_name}")
    print()

def string_and_formatting_demo(student):
    print("=== String Operations & Formatting ===")
    name = student["name"]
    # Demonstrate concatenation and f-strings
    concat = "Name: " + name
    fstring = f"Roll No: {student['roll_no']} | Program: {student['program']}"
    print("Concatenation ->", concat)
    print("f-string ->", fstring)

    # Escape characters
    print("Escapes: Tab\\t and Newline\\n demonstration:")
    print("Line1\tTabbed\nLine2 on new line \"Quoted text\"")

    # String methods (at least 5)
    print("\nString methods demonstrations on the name provided:")
    print("upper()   ->", name.upper())
    print("lower()   ->", name.lower())
    print("title()   ->", name.title())
    print("strip()   ->", name.strip())
    print("replace() ->", name.replace(" ", "_"))
    print("count()   -> occurrences of 'a' or 'A' ->", name.lower().count("a"))
    print()

def print_profile(student):
    print("-" * 40)
    print("\t\tSTUDENT PROFILE SYSTEM")
    print("-" * 40)
    print(f"Name:            {student['name']}")
    print(f"Roll No:         {student['roll_no']}")
    print(f"Course:          {student['program']}")
    print(f"University:      {student['university']}")
    print(f"City:            {student['city']}")
    print(f"Age:             {student['age']}")
    print(f"Hobby:           {student['hobby']}")
    print("-" * 40)
    print("\tWelcome to Python Programming !")
    print("-" * 40)
    print()

def bonus_save_profile(student):
    choice = input("Do you want to save your profile to file? (yes/no): ").strip().lower()
    if choice in ("yes", "y"):
        filename = "student_profile.txt"
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write("STUDENT PROFILE\n")
                f.write("-" * 30 + "\n")
                for k, v in student.items():
                    f.write(f"{k.capitalize()}: {v}\n")
                f.write("-" * 30 + "\n")
            print(f"Profile saved successfully to '{filename}'.")
        except Exception as e:
            print("Error saving file:", e)
    else:
        print("Profile not saved.")
    print()

def main():
    welcome()
    student = get_student_info()
    print()
    operators_demo()
    string_and_formatting_demo(student)
    print_profile(student)
    bonus_save_profile(student)
    print("End of program. Thank you!")

if __name__ == "__main__":
    main()
