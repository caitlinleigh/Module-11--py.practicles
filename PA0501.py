"""if mark >= 50
print(student_name, "has passed")
else
print(student_name, "has failed")
"""




student_name = input("Enter student name: ")
mark = int(input("Enter student mark: ")) # 1. input() returns a string, so mark must be converted to an integer before comparing it with 50.

if mark >= 50: # 2. The if condition is missing a colon (:).
    print(student_name, "has passed") # 3. The print statement must be indented because it belongs to the if statement.
else: # 4. The else statement is also missing a colon (:).
    print(student_name, "has failed") # 5. The print statement must be indented because it belongs to the else statement.
