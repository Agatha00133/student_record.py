official_courses = {
    "Math", "Physics", "Computer Science", "Biology", "Chemistry",
    "Statistics", "English", "Economics", "History", "Philosophy",
    "Sociology", "Political Science", "Geography", "Psychology", "Art",
    "Music", "Engineering", "Law", "Medicine", "Business"
}


students = {}


def create_student():
    username = input("Enter unique username: ")

    if username in students:
        print("Username already exists!")
        return

    name = input("Enter name: ")
    age = int(input("Enter age: "))

    print("Enter courses (separated by comma): ")
    courses_input = input()
    courses = set(c.strip() for c in courses_input.split(","))

    
    valid_courses = courses.intersection(official_courses)

    city = input("Enter city: ")
    zip_code = input("Enter zip code: ")

    students[username] = {
        "name": name,
        "age": age,
        "courses": valid_courses,
        "address": {
            "city": city,
            "zip": zip_code
        }
    }

    print("Student created successfully!\n")



def display_student(username):
    if username in students:
        print(students[username])
    else:
        print("Student not found!")



def display_courses(username):
    if username in students:
        print("Courses:", students[username]["courses"])
    else:
        print("Student not found!")



def display_zip(username):
    if username in students:
        print("Zip Code:", students[username]["address"]["zip"])
    else:
        print("Student not found!")



def display_city(username):
    if username in students:
        print("City:", students[username]["address"]["city"])
    else:
        print("Student not found!")



def add_course(username):
    if username not in students:
        print("Student not found!")
        return

    course = input("Enter course to add: ")

    if course not in official_courses:
        print("Course not offered!")
        return

    if course in students[username]["courses"]:
        print("Course already exists!")
    else:
        students[username]["courses"].add(course)
        print("Course added successfully!")


def remove_course(username):
    if username not in students:
        print("Student not found!")
        return

    course = input("Enter course to remove: ")

    if course in students[username]["courses"]:
        students[username]["courses"].remove(course)
        print("Course removed successfully!")
    else:
        print("Course not found!")



def update_student(username):
    if username not in students:
        print("Student not found!")
        return

    student = students[username]

    student["name"] = input("Enter new name: ")
    student["age"] = int(input("Enter new age: "))
    student["address"]["city"] = input("Enter new city: ")
    student["address"]["zip"] = input("Enter new zip code: ")

    print("Student updated successfully!")



def total_students():
    print("Total students:", len(students))



def menu():
    while True:
        print("\n===== STUDENT RECORD SYSTEM =====")
        print("1. Create Student")
        print("2. Display Student")
        print("3. Display Courses")
        print("4. Display Zip Code")
        print("5. Display City")
        print("6. Add Course")
        print("7. Remove Course")
        print("8. Update Student")
        print("9. Total Students")
        print("10. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_student()
        elif choice == "2":
            display_student(input("Enter username: "))
        elif choice == "3":
            display_courses(input("Enter username: "))
        elif choice == "4":
            display_zip(input("Enter username: "))
        elif choice == "5":
            display_city(input("Enter username: "))
        elif choice == "6":
            add_course(input("Enter username: "))
        elif choice == "7":
            remove_course(input("Enter username: "))
        elif choice == "8":
            update_student(input("Enter username: "))
        elif choice == "9":
            total_students()
        elif choice == "10":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")



menu()
