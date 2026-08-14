import statistics
import json

studentNames = ["John", "Mary", "Peter"]
marks = [78, 65, 72]

# Calculate the mean
mean_mark = statistics.mean(marks)

# Calculate the median
median_mark = statistics.median(marks)

# Display the results
print("Student marks:", marks)
print("Mean mark:", mean_mark)
print("Median mark:", median_mark)

# Save student information to a JSON file
studentInfo = {
    "students": studentNames,
    "marks": marks,
    "mean": mean_mark,
    "median": median_mark
}

with open("studentInfo.json", "w") as file:
    json.dump(studentInfo, file, indent=4)

print("Student information saved to JSON file.")
