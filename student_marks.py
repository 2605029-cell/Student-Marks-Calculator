# Accept marks for three subjects from the user
maths = float(input("Enter marks for Mathematics: "))
python_marks = float(input("Enter marks for Python: "))
chemistry = float(input("Enter marks for Chemistry: "))

# Calculate the total and average marks
total = maths + python_marks + chemistry
average = total / 3

# Assign a grade based on the average
if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

# Display the final result
print("\n--- Student Result ---")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
