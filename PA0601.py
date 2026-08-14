import random

def creatingStudentId():
    studentId = ""
    for i in range(1, 6):
        num = str(random.randint(0, 9))
        studentId = studentId + num
    return studentId

ID = creatingStudentId()
verificationCode = random.randint(1000, 9999)

print(f"studentNumber: {ID}")
print(f"verificationCode: {verificationCode}")