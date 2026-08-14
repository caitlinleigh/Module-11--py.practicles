def login():
    """Authenticate the user before allowing access to the system."""
    
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "1234":
        print("Login successful!")
        return True
    else:
        print("Invalid username or password.")
        return False


def capture_student():
    """Capture and return the student's information and marks."""

    student = {}

    # Get the student's personal information.
    student["name"] = input("Enter student name: ")
    student["surname"] = input("Enter student surname: ")

    # Convert marks from strings to floating-point numbers.
    student["programming"] = float(input("Enter Programming mark: "))
    student["database"] = float(input("Enter Database mark: "))
    student["web"] = float(input("Enter Web Development mark: "))

    return student


def calculate_results(student):
    """Calculate the total and average marks for a student."""

    # Add all three subject marks to calculate the total.
    total = (
        student["programming"]
        + student["database"]
        + student["web"]
    )

    # Divide the total by the number of subjects to calculate the average.
    average = total / 3

    student["total"] = total
    student["average"] = average

    return student


def display_results(student):
    """Display the student's information and calculated results."""

    print("\n----- STUDENT RESULTS -----")
    print(f"Name: {student['name']} {student['surname']}")
    print(f"Programming: {student['programming']}")
    print(f"Database: {student['database']}")
    print(f"Web Development: {student['web']}")
    print(f"Total: {student['total']}")
    print(f"Average: {student['average']:.2f}")


def save_results(student):
    """Save the student's results to a text file."""

    # Open the file in write mode and save the results.
    with open("student_results.txt", "w") as file:
        file.write(f"Name: {student['name']} {student['surname']}\n")
        file.write(f"Programming: {student['programming']}\n")
        file.write(f"Database: {student['database']}\n")
        file.write(f"Web Development: {student['web']}\n")
        file.write(f"Total: {student['total']}\n")
        file.write(f"Average: {student['average']:.2f}\n")

    print("Results saved successfully!")


def read_results():
    """Read and display previously saved student results."""

    try:
        # Open the saved file in read mode.
        with open("student_results.txt", "r") as file:
            print("\n----- SAVED RESULTS -----")
            print(file.read())

    except FileNotFoundError:
        print("No saved results found.")


def display_menu():
    """Display the main menu options to the user."""

    print("\n===== STUDENT RESULTS MANAGEMENT SYSTEM =====")
    print("1. Capture student information")
    print("2. Display student results")
    print("3. Save results to file")
    print("4. Read results from file")
    print("5. Exit")


def main():
    """Control the main flow of the Student Results Management System."""

    student = None

    # The user must log in before accessing the system.
    if login():

        while True:
            display_menu()

            choice = input("Enter your choice: ")

            if choice == "1":
                student = capture_student()
                student = calculate_results(student)
                print("Student information captured successfully.")

            elif choice == "2":
                if student:
                    display_results(student)
                else:
                    print("Please capture student information first.")

            elif choice == "3":
                if student:
                    save_results(student)
                else:
                    print("Please capture student information first.")

            elif choice == "4":
                read_results()

            elif choice == "5":
                print("Exiting system...")
                break

            else:
                # Handle any menu option that is not 1-5.
                print("Invalid option. Please choose between 1 and 5.")


# Start the program by calling the main function.
main()
