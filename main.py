print("Ashesi University Grade Checker")

student_name = input("Enter your name: ")
student_id = input("Enter your student ID: ")
academic_year = input("Enter your current academic year: ")

passed_courses = 0
total_marks = 0
total_grade_points = 0

course_1_name = input("Enter course 1 name: ")
course_1_mark = float(input("Enter course 1 mark: "))

course_2_name = input("Enter course 2 name: ")
course_2_mark = float(input("Enter course 2 mark: "))

course_3_name = input("Enter course 3 name: ")
course_3_mark = float(input("Enter course 3 mark: "))

course_names = [course_1_name, course_2_name, course_3_name]
course_marks = [course_1_mark, course_2_mark, course_3_mark]

course_grades = []
course_remarks = []

if any(mark < 0 or mark > 100 for mark in course_marks):
    print("Invalid mark entered. Marks must be between 0 and 100.")

else:

    for i in range(3):

        mark = course_marks[i]

        if mark >= 90:
            grade = "A+"
            grade_point = 4.0
            remark = "Excellent"

        elif mark >= 80:
            grade = "A"
            grade_point = 4.0
            remark = "Distinction"

        elif mark >= 75:
            grade = "B+"
            grade_point = 3.5
            remark = "Very good"

        elif mark >= 70:
            grade = "B"
            grade_point = 3.0
            remark = "Good"

        elif mark >= 65:
            grade = "C+"
            grade_point = 2.5
            remark = "Satisfactory"

        elif mark >= 60:
            grade = "C"
            grade_point = 2.0
            remark = "Barely satisfactory"

        elif mark >= 55:
            grade = "D+"
            grade_point = 1.5
            remark = "Weak pass"

        elif mark >= 50:
            grade = "D"
            grade_point = 1.0
            remark = "Weak pass"

        elif mark >= 40:
            grade = "E"
            grade_point = 0.5
            remark = "Fail"

        else:
            grade = "F"
            grade_point = 0.0
            remark = "Fail"

        course_grades.append(grade)
        course_remarks.append(remark)

        total_marks = total_marks + mark
        total_grade_points = total_grade_points + grade_point

        if mark >= 50:
            passed_courses = passed_courses + 1

    average = total_marks / 3
    potential_GPA = total_grade_points / 3

    if passed_courses == 3:
        overall_result = "PASS"
        progression = "ELIGIBLE TO PROGRESS"

    else:
        overall_result = "FAIL"
        progression = "INELIGIBLE FOR PROGRESSION"

    if passed_courses == 3:
        if potential_GPA >= 3.90:
            honours = "Summa Cum Laude"

        elif potential_GPA >= 3.70:
            honours = "Magna Cum Laude"

        elif potential_GPA >= 3.50:
            honours = "Cum Laude"

        else:
            honours = "No Honours"

    else:
        honours = "No Honours"

    if progression == "ELIGIBLE TO PROGRESS":
        print("Congratulations", student_name,
              "enjoy your next academic year!")

    else:
        print("Unfortunately", student_name,
              "you may not go forward, better luck next year.")

    print("\n------ STUDENT RESULTS ------")
    print("Student Name:", student_name)
    print("Student ID:", student_id)
    print("Academic Year:", academic_year)
    print("Average:", round(average, 2))
    print("Potential GPA:", round(potential_GPA, 2))
    print("Projected Honours:", honours)
    print("Overall Result:", overall_result)
    print("Progression Status:", progression)

    print("\n------ COURSE RESULTS ------")

    for i in range(3):
        print("\nCourse:", course_names[i])
        print("Mark:", course_marks[i])
        print("Grade:", course_grades[i])
        print("Remark:", course_remarks[i])
