marks = [ 78,65,80 ]
total = 0

for mark in marks:
     total += mark
     average = total/ len(marks)
     if average >= 50:
          print("pass")

     else:
          print("fail")