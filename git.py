"""Simple student marks summary script"""

# Get student name and marks for 3 subjects
student_name = input("Enter student name: ")
mark1 = float(input("Enter mark for Subject 1: "))
mark2 = float(input("Enter mark for Subject 2: "))
mark3 = float(input("Enter mark for Subject 3: "))

print("\nMarks entered:")
print("Subject 1:", mark1)
print("Subject 2:", mark2)
print("Subject 3:", mark3)

# Display student details
print("\nStudent Name:", student_name)
print("Marks in Subject 1:", mark1)
print("Marks in Subject 2:", mark2)
print("Marks in Subject 3:", mark3)

# Calculate and display totals, average, highest and lowest
total_marks = mark1 + mark2 + mark3
average_marks = total_marks / 3
highest_marks = max(mark1, mark2, mark3)
lowest_marks = min(mark1, mark2, mark3)

print("\n--- Result ---")
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)

# Display comparisons
print("\n--- Comparisons ---")
print("Is Subject 1 mark greater than Subject 2 mark?", mark1 > mark2)
print("Is Subject 3 mark equal to Subject 1?", mark3 == mark1)