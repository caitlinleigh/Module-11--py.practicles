import os
import datetime
import math


marks = [78, 65, 72]

total_mark = sum(marks)
average_mark = total_mark / len(marks)

if os.path.exists("student_results.txt"):
    print("student_results.txt exists.")
else:
    print("student_results.txt does not exist.")


print("Current working directory:", os.getcwd())


if not os.path.exists("student_records"):
    os.mkdir("student_records")
    print("student_records folder created.")
else:
    print("student_records folder already exists.")


current_date_time = datetime.datetime.now()
print("Current date and time:", current_date_time)


result_date = datetime.datetime.now()

with open("student_results.txt", "w") as file:
    file.write("Student Results\n")
    file.write("Results created on: " + str(result_date) + "\n")


formatted_date = result_date.strftime("%d %B %Y")
print("Formatted date:", formatted_date)

# Mathematical Operations


rounded_up = math.ceil(average_mark)
print("Average mark rounded upwards:", rounded_up)


rounded_down = math.floor(average_mark)
print("Average mark rounded downwards:", rounded_down)

square_root = math.sqrt(total_mark)
print("Square root of total mark:", square_root)