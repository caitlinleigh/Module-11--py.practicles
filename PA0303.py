def save_resuts():
    my_file = open("student_results.txt", 'w')
    student_number = input("Enter your student number: ")
    full_name = input("Enter your ful name: ")
    course = input("Enter course name: ")
    subject_marks = float(input("Enter your programming mark: ")), int(input("Enter your database mark: ")), int(input("Enter your web development mark"))
    total_marks = sum(subject_marks)
    average_marks = total_marks / len(subject_marks)
    final_grade = "pass" if average_marks >= 50 else "fail"
    date = input("Enter the date (YYYY-MM-DD): ")
    my_file.write(f"student number: {student_number}\nfull name: {full_name}\ncourse: {course}\nprogramming mark: {subject_marks[0]}\ndatabase mark: {subject_marks[1]}\nWeb development mark: {subject_marks[2]}\ntotal marks: {total_marks}\nAverage marks; {average_marks:.2f}\nfinal grade; {final_grade}\ndate: {date}\n")
    my_file.close()


def read_results():
        my_file = open("student_results.txt", "r")            
        print(my_file.read())
        my_file.close()

        read_results()