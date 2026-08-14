#Student Information 
student_number="ST123456"
student_name="Caitin"
student_surname="Mclean"
student_age= 20 
course_name="NQF level 5 Software develpment"
full_time_student= True
#Marks of student 
programming_mark =85 
database_mark = 72
web_development_mark = 70
#Registration FEE 
registration_fee= 2500.00

#Join the student's name and surname 
full_name= student_name + "" + student_surname
print("full Name:", full_name)

#Covert the course name to uppercase 
course_name =course_name.upper()
print("Course Name (Uppercase):" ,Course_Upper)

#Display the number of characters in the students  full name 
print("Number of characters in the full name:" , len(full_name))

#Round the registration fee to two decimal places
rounded_fee = rounded(registration_fee, 2)
print("Registration Fee:", rounded_fee)

# Convert ,arks entered as strings into floating-point numbers 
programming_mark = float(programming_mark)
database_mark = float(database_mark)
web_development_mark = float(web_development_mark)

print("Programming Mark:" , programming_mark)
print("Database Mark:" , database_mark)
print("Web Development Mark:" , web_development_mark)

#Displaying the students full information using a f-string 
print(f"""
Student Number: {student_number}
full Name: {full_name}
Age: {student_age}
Course: {course_name}
Full time student: {full_time_student}
Programming Mark: {programming_mark}
Database Mark: {database_mark}
Web Development Mark: {web_development_mark}
Registration Fee: R{rounded_fee:.2f}
""")