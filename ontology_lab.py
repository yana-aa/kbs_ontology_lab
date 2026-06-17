
students = {"Mary", "Brian", "Linda"}
lecturers = {"Dr. Otieno", "Prof. Gitonga"}
courses = {"APT3020", "IST4040", "APT2010"}
departments = {"Computer Science", "Information Systems"}
classrooms = {"Lab A", "Auditorium 1"}


enrollments = {
    "Mary": ["APT3020", "IST4040"],
    "Brian": ["APT3020"],
    "Linda": ["APT3020"]
}


teaching_assignments = {
    "Dr. Otieno": ["APT3020"],
    "Prof. Gitonga": ["IST4040"]
}

course_departments = {
    "APT3020": "Computer Science",
    "IST4040": "Computer Science",
    "APT2010": "Information Systems"
}

prerequisites = {
    "APT4040": "APT3020",
    "IST4040": "APT3020"
}

classroom_allocations = {
    "APT3020": "Lab A",
    "IST4040": "Auditorium 1"
}


def get_student_courses(student_name):
    """1. Which courses is a student enrolled in?"""
    return enrollments.get(student_name, [])


def get_course_lecturer(course_code):
    """2. Which lecturer teaches a course?"""
    for lecturer, assigned_courses in teaching_assignments.items():
        if course_code in assigned_courses:
            return lecturer
    return "Unknown Lecturer"


def get_department_courses(department_name):
    """3. Which courses belong to a department?"""
    matching_courses = []
    for course, dept in course_departments.items():
        if dept == department_name:
            matching_courses.append(course)
    return matching_courses


def get_students_in_course(course_code):
    """4. Which students are taking a specific course?"""
    matching_students = []
    for student, assigned_courses in enrollments.items():
        if course_code in assigned_courses:
            matching_students.append(student)
    return matching_students


def can_take_course(student_name, course_code):
    """
    5. Can a student take a course based on prerequisites?
    Returns a tuple: (True/False, explanation_string)
    """
  
    if course_code not in prerequisites:
        return True, "Yes. No prerequisites required."
    
    required_prereq = prerequisites[course_code]
    student_completed_courses = enrollments.get(student_name, [])
    
    if required_prereq in student_completed_courses:
        return True, f"Yes. Met prerequisite: {required_prereq}"
    else:
        return False, f"No. Missing prerequisite: {required_prereq}"
    


if __name__ == "__main__":
    
    print("Courses taken by Mary:")
    for course in get_student_courses("Mary"):
        print(f" - {course}")
    print()

    print("Lecturer teaching APT3020:")
    print(f" - {get_course_lecturer('APT3020')}")
    print()

   
    print("Courses in Computer Science Department:")
    for course in get_department_courses("Computer Science"):
        print(f" - {course}")
    print()

   
    print("Students taking APT3020:")
    for student in ["Mary", "Brian", "Linda"]:
        if student in get_students_in_course("APT3020"):
            print(f" - {student}")
    print()

    
    print("Can Mary take APT4040?")
    allowed, reason = can_take_course("Mary", "APT4040")
    if not allowed:
        print(f"No. Missing prerequisite: {prerequisites['APT4040']}")
    else:
        print(reason)