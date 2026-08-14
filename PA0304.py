def capture_student():
    student_number = input("Enter student number: ")
    student_name =   input("Enter student name:   ")
    student_surname = input("Enter student surname: ")
    student_age = int(input ( "Enter student age: "  ))
    student_course = input("Enter student course: ")
    programming_mark = float (input("Enter programming mark: "  ))
    database_mark =  float (input("Enter database mark: " ))
    web_development_mark = float (input("Enter web development mark: " ))

    print(f"student number : {student_number}")
    print(f"full name      : {student_name}    {student_surname}")
    print(f"age            : {student_age}")
    print(f"course         : {student_course}") 
    print(f"programming mark :  {programming_mark}")
    print(f"database mark    :  {database_mark}")
    print(f"web development mark  : {web_development_mark}")

    #call the function to capture student information
    capture_student()