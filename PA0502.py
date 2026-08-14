try:
    # Try to convert the user's input into an integer.
    mark = int(input("Enter student mark: "))

    print(f"Student mark: {mark}")

except ValueError:
    # This runs if the user enters something that is not a number.
    print("Error: Please enter a valid number.")

else:
    # This runs when the input is successfully converted.
    print("Mark entered successfully.")

finally:
    # This always runs, whether an error occurred or not.
    print("Program finished.")
