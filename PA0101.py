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

#Displaying information 
print("student number:" , student_number)
print("student name:", student_name)
print("student surname:" , student_surname)
print("student age:" , student_age)
print("course name:" , course_name)
print("full time student:" , full_time_student)
print("programming mark:" , programming_mark)
print("database mark:" , database_mark)
print("web development mark:" , web_development_mark)
print("registration fee:" , registration_fee)

#Displaying data type 
print(type(student_number))
print(type(student_name))
print(type(student_surname))
print(type(student_age))
print(type(course_name))
print(type(full_time_student))
print(type(programming_mark))
print(type(database_mark))
print(type(web_development_mark))
print(type(registration_fee))

#Converting one string value to an variable 
age_string ="20"
converted_age = int(age_string)

print("Age is a string:" ,age_string)
print(type(age_string))

print("Converted age:" , converted_age)
print(type(converted_age))