# analysis.py
# This file displays class toppers and subject-wise analysis.
# It uses the same students list that is shared by main.py.


def calculate_total(student):
    # Add the marks of all subjects for one student.
    return sum(student["marks"].values())


def calculate_percentage(student):
    # Calculate the student's percentage.
    marks = student["marks"]

    if not marks:
        return 0

    total = calculate_total(student)
    maximum = len(marks) * 100

    return (total / maximum) * 100


def view_toppers(students):
    # Display students in order of highest percentage.
    print("\n--- Class Toppers / Ranking ---")

    if len(students) == 0:
        print("No student records available.")
        return

    # Make a separate list so the original students list is not changed.
    ranking = students.copy()

    # Sort students from highest to lowest percentage.
    ranking.sort(key=calculate_percentage, reverse=True)

    position = 1

    for student in ranking:
        percent = calculate_percentage(student)
        total = calculate_total(student)

        print("\nPosition:", position)
        print("Student ID:", student["id"])
        print("Student Name:", student["name"])
        print("Total Marks:", total, "/", len(student["marks"]) * 100)
        print("Percentage:", round(percent, 2), "%")

        position += 1


def subject_analysis(students):
    # Display average, highest and lowest marks for each subject.
    print("\n--- Subject Analysis ---")

    if len(students) == 0:
        print("No student records available.")
        return

    # Get the subject names from the first student's marks.
    subjects = students[0]["marks"].keys()

    for subject in subjects:
        marks_list = []

        # Collect this subject's marks from every student.
        for student in students:
            if subject in student["marks"]:
                marks_list.append(student["marks"][subject])

        if len(marks_list) > 0:
            average = sum(marks_list) / len(marks_list)
            highest = max(marks_list)
            lowest = min(marks_list)

            print("\nSubject:", subject)
            print("Average Marks:", round(average, 2), "/ 100")
            print("Highest Marks:", highest, "/ 100")
            print("Lowest Marks:", lowest, "/ 100")
