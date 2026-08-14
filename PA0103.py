# Subject marks
programming_mark = 85
database_mark = 72
web_development_mark = 70

#Calculate the total mark (Addition)
total_mark = programming_mark + database_mark + web_development_mark

#Calculate the average mark (Division)
average_mark = total_mark / 3

#Determine the highest mark
highest_mark = max(programming_mark, database_mark, web_development_mark)

#Determine the lowest mark
lowest_mark = min(programming_mark, database_mark, web_development_mark)

# Display results
print("Total Mark:", total_mark)
print("Average Mark:", average_mark)
print("Highest Mark:", highest_mark)
print("Lowest Mark:", lowest_mark)

#Check whether the average is greater than or equal to 50
print("Average >= 50:", average_mark >= 50)

#Check whether all three marks are greater than or equal to 40 (and)
print("All marks >= 40:",
      programming_mark >= 40 and
      database_mark >= 40 and
      web_development_mark >= 40)

# 7. Check whether at least one subject mark is greater than or equal to 75 (or)
print("At least one mark >= 75:",
      programming_mark >= 75 or
      database_mark >= 75 or
      web_development_mark >= 75)

# 8. Examples of the required operators

# Less than (<)
print("Database mark < Programming mark:",
      database_mark < programming_mark)

# Equal to (==)
print("Web Development mark == 70:",
      web_development_mark == 70)