

def get_age():
    """Get a valid student age from the user."""

    while True:
        try:
            age = int(input("Enter student age: "))

            if age < 0:
                print("Error: Age cannot be negative.")
            else:
                return age

        except ValueError:
            print("Error: Please enter a valid number for age.")

def get_mark(subject):
    """Get a valid mark between 0 and 100."""

    while True:
        try:
            mark = float(input(f"Enter {subject} mark: "))

            # Check that the mark is within the valid range.
            if mark < 0:
                print("Error: Mark cannot be below 0.")

            elif mark > 100:
                print("Error: Mark cannot be above 100.")

            else:
                return mark

        except ValueError:
            print("Error: Please enter a number for the mark.")


get_age()
get_mark(subject="programming")
