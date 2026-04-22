courses_offered = {
 "Math", "Physics", "Computer Science", "Biology", "Chemistry",
"Statistics", "English", "Economics", "History", "Philosophy",
"Sociology", "Political Science", "Geography", "Psychology", "Art",
"Music", "Engineering", "Law","Medicine", "Business"}


students = {}

def add_student():
    username = input("Enter a username: ")

    
    if username in students:
        print("Username already exists!")
        return

    name = input("Enter name: ")
    age = int(input("Enter age: "))

    print("\nAvailable courses:")
    for course in courses_offered:
        print("-", course)

