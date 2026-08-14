choice = 0 

while choice != 5:
    print("1. Capture student information")
    print("2. Display student results")
    print("3. Save results to file")
    print("4. Read results to file")
    print("5. Exit")

    choice = int(input("Enter your choice(1-5):"))

    if choice == 1:
        my_file = open("myfile.txt" , "w")
        my_file.write("student information\n")
        student_name = input("Enter student name: ")
        student_id = input("Enter student ID: ")
        programming_mark = float(input("Enter programming mark: "))
        database_mark = float(input("Enter database mark: "))
        web_development_mark = float(input("Enter web development mark: "))
        my_file.write(f"name:{student_name}\nID: {student_id}\nprogramming mark: {programming_mark}\nDatabase mark: {database_mark}")
        my_file.close()
    elif choice == 2:
        my_file = open("myfile.txt", "r+")
        print(my_file.read(150))
        my_file.close()
    elif choice == 3:
        my_file = open("myfile.txt", "a")
        my_file.write(input("Enter additional information:") + "\n")    
        my_file.close()
    elif choice == 4:
        my_file = open("myfile.txt", "r")    
        print(my_file.read())
        my_file.close()
    elif choice == 5:
        print("Existing...")    
        break
    else:
        print("Invalid choice. please try again.")