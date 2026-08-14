# dictionary 
subjects = {
    "programming" : 78,
    "database": 65,
    "web development": 80,
}

total_mark = 0
subject_count = 0

for subject, mark in subjects.items():
    print(f"{subject}: {mark}")
    total_mark  += mark
    subject_count += 1

    print(f"total mark:{total_mark}")
    print(f"averge mark:{total_mark/subject_count. else0}")
