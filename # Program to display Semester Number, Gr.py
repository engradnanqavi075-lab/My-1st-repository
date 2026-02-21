# Input semester number
semester = int(input("Enter Semester Number: "))

# Input number of subjects (5)
num_subjects = int(input("Enter number of subjects (5): "))

if num_subjects not in [5,]:
    print("Invalid number of subjects! Please enter 5")
else:
    total_points = 0
    grades = []

    # Input grade points for each subject
    for i in range(1, num_subjects + 1):
        grade = float(input(f"Enter grade point for Subject {i}: "))
        grades.append(grade)
        total_points += grade

    # Calculate CGPA
    cgpa = total_points / num_subjects

    # Display results
    print("\n----- Result -----")
    print("Semester:", semester)
    print("Grades:", grades)
    print("CGPA:", round(cgpa, 2))